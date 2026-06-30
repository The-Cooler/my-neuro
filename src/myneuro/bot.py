import asyncio
import os
from concurrent.futures.thread import ThreadPoolExecutor
from pathlib import Path
from queue import Queue
from typing import List

from loguru import logger
from myneuro.data.prompt import TTSPrompt
from myneuro.data.pipeline.asr import ASRStreamQuery
from myneuro.data.pipeline.img_cap import ImgCapQuery
from myneuro.data.pipeline.llm import LLMQuery, LLMPrediction
from myneuro.data.pipeline.milvus import MilvusInsert, InsertRow, MilvusQuery
from myneuro.data.pipeline.ocr import OCRQuery
from myneuro.data.pipeline.tts import TTSQuery
from myneuro.data.pipeline.vla import ShowUiQuery

from myneuro.agent.api import sentiment_analyse, translate, summary_history, find_file, model_scale, sentiment_score, \
    memory_score
from myneuro.common.concurrent.abs_runnable import stop_all_runnable
from myneuro.common.concurrent.killable_thread import KillableThread, kill_all_threads
from myneuro.common.enumerator import Language
from myneuro.common.io.api import save_audio
from myneuro.common.io.file_type import AudioFileType
from myneuro.common.utils import audio_util, math_util
from myneuro.common.utils.img_util import is_image_uniform
from myneuro.common.utils.str_util import split_by_punc, is_blank
from myneuro.event.event_data import DeviceMicrophoneVADEvent, DeviceKeyboardPressEvent, DeviceScreenCapturedEvent, \
    PipelineOutputLLMEvent, \
    PipelineImgCapEvent, \
    QQMessageEvent, DeviceMicrophoneSwitchEvent, PipelineOutputTTSEvent, PipelineASREvent, \
    PipelineOCREvent, SecondEvent, ConfigFileModifiedEvent, LiveStreamDanmakuEvent, DeviceSpeakerPlayEvent
from myneuro.event.event_emitter import emitter
from myneuro.event.registry import EventKeyRegistry
from myneuro.framework.base_bot import BaseBot
from myneuro.manager.config_manager import get_config
from myneuro.pipeline.ocr.ocr_sync import avg_confidence, stringify

_config = get_config()


class ZerolanLiveRobot(BaseBot):
    def __init__(self):
        super().__init__()
        self.cur_lang = Language.ZH
        self.tts_prompt_manager.set_lang(self.cur_lang)
        self._timer_flag = True
        self.tts_thread_pool = ThreadPoolExecutor(max_workers=1)
        self.enable_exp_memory = _config.system.enable_intelligent_memory
        self.enable_sentiment_analysis = _config.system.enable_sentiment_analysis
        self.enable_split_by_punc = _config.system.enable_clause_split
        self.subtitles_queue = Queue()
        self.init()
        logger.info("🤖 Zerolan Live Robot：服务初始化成功。")

    async def start(self):
        logger.info("🤖 Zerolan Live Robot：运行中...")
        async with asyncio.TaskGroup() as tg:
            tg.create_task(emitter.start())
            if self.model_manager is not None:
                self.model_manager.scan()

            threads = []
            if _config.system.default_enable_microphone:
                vad_thread = KillableThread(target=self.mic.start, daemon=True, name="VADThread")
                threads.append(vad_thread)

            if self.keyboard is not None:
                keyboard_thread = KillableThread(target=self.keyboard.start, daemon=True, name="KeyboardThread")
                threads.append(keyboard_thread)

            speaker_thread = KillableThread(target=self.speaker.start, daemon=True, name="SpeakerThread")
            threads.append(speaker_thread)

            if self.playground:
                playground_thread = KillableThread(target=self.playground.start, daemon=True, name="PlaygroundThread")
                threads.append(playground_thread)

            if self.res_server:
                res_server_thread = KillableThread(target=self.res_server.start, daemon=True, name="ResServerThread")
                threads.append(res_server_thread)

            if self.obs is not None:
                obs_client_thread = KillableThread(target=self.obs.start, daemon=True, name="ObsClientThread")
                threads.append(obs_client_thread)

            if self.live2d_viewer is not None:
                live2d_viewer_thread = KillableThread(target=self.live2d_viewer.start, daemon=True,
                                                      name="Live2DViewerThread")
                threads.append(live2d_viewer_thread)

            if self.game_agent:
                game_agent_thread = KillableThread(target=self.game_agent.start, daemon=True, name="GameAgentThread")
                threads.append(game_agent_thread)

            for thread in threads:
                thread.start()

            # tg.create_task(emitter.start())
            if self.bilibili:
                def start_bili():
                    asyncio.run(self.bilibili.start())

                bili_thread = KillableThread(target=start_bili, daemon=True, name="BilibiliThread")
                bili_thread.start()
            if self.youtube:
                tg.create_task(self.youtube.start())
            if self.twitch:
                tg.create_task(self.twitch.start())
            if self.config_page:
                tg.create_task(self.config_page.start())
            elapsed = 0
            while self._timer_flag:
                await asyncio.sleep(1)
                emitter.emit(SecondEvent(elapsed=elapsed))
                elapsed += 1

        for thread in threads:
            thread.join()

    async def stop(self):
        self.tts_thread_pool.shutdown()
        emitter.stop()
        kill_all_threads()
        await stop_all_runnable()
        logger.info("再见！")

    def init(self):
        @emitter.on(EventKeyRegistry.Playground.CONNECTED)
        def on_playground_connected(_):
            self.mic.pause()
            logger.info("ZerolanPlayground 客户端已连接，关闭本地麦克风。")
            if self.playground:
                self.playground.load_live2d_model(
                    bot_id=self.bot_id,
                    bot_display_name=self.bot_name,
                    model_dir=self.live2d_model
                )
            logger.info(f"Live2D 模型已加载：{self.live2d_model}")

        @emitter.on(EventKeyRegistry.Playground.DISCONNECTED)
        def on_playground_disconnected(_):
            # self.vad.resume()
            # logger.info("Because ZerolanPlayground client disconnected, open the local microphone.")
            pass

        @emitter.on(EventKeyRegistry.Device.KEYBOARD_HOTKEY_PRESS)
        def hotkey_handler(event: DeviceKeyboardPressEvent):
            logger.info(f'热键切换：{event.hotkey}')
            # 判断 hotkey 内容
            try:
                if event.hotkey == _config.system.microphone_hotkey:
                    if _config.system.default_enable_microphone:
                        # 麦克风对象锁
                        with self.keyboard.microphone_state_lock:
                            if self.mic.is_set_talk_enabled_event():
                                logger.debug(f'热键切换：麦克风关闭')

                                # 关麦
                                self.mic.unset_talk_enabled_event()

                                # 强制 emit 已经收集的片段
                                self.mic.force_commit(is_emit=True)

                                # TODO: 播放停止提示音
                                pass
                            else:
                                logger.debug(f'热键切换：麦克风开启')

                                # 仅清空可能遗留的音频
                                self.mic.force_commit(is_emit=False)

                                # TODO: 播放开始提示音，block=True
                                pass

                                # 开麦
                                self.mic.set_talk_enabled_event()
                    else:
                        logger.info(f'麦克风在 config.yaml 中被禁用')
                elif False:
                    # example
                    pass
            except Exception as e:
                logger.exception(e)

        @emitter.on(EventKeyRegistry.Device.MICROPHONE_SWITCH)
        def on_open_microphone(event: DeviceMicrophoneSwitchEvent):
            if self.mic.is_recording:
                if event.switch:
                    logger.warning("麦克风已经恢复。")
                    return
                self.mic.pause()
            else:
                if not event.switch:
                    logger.warning("麦克风已经暂停。")
                    return
                self.mic.resume()

        @emitter.on(EventKeyRegistry.Device.MICROPHONE_VAD)
        def on_service_vad_speech_chunk(event: DeviceMicrophoneVADEvent):
            logger.debug("收到 `SpeechEvent`。")
            speech, channels, sample_rate = event.speech, event.channels, event.sample_rate
            query = ASRStreamQuery(is_final=True, audio_data=speech, channels=channels, sample_rate=sample_rate,
                                   media_type=event.audio_type.value)

            for prediction in self.asr.stream_predict(query):
                logger.info(f"ASR: {prediction.transcript}")
                if is_blank(prediction.transcript):
                    continue
                emitter.emit(PipelineASREvent(prediction=prediction))
                logger.debug("ASREvent 已发送。")

        @emitter.on(EventKeyRegistry.Pipeline.ASR)
        def asr_handler(event: PipelineASREvent):
            logger.debug("收到 `ASREvent`。")
            prediction = event.prediction
            if self.playground:
                self.playground.add_history(role="user", text=prediction.transcript, username=self.master_name)
            if "打开浏览器" in prediction.transcript:
                if self.browser is not None:
                    self.browser.open("https://www.bing.com")
            elif "关闭浏览器" in prediction.transcript:
                if self.browser is not None:
                    self.browser.close()
            elif "网页搜索" in prediction.transcript:
                if self.browser is not None:
                    self.browser.move_to_search_box()
                    text = prediction.transcript[4:]
                    self.browser.send_keys_and_enter(text)
            elif "游戏" in prediction.transcript:
                self.game_agent.exec_instruction(prediction.transcript)
            elif "看见" in prediction.transcript:
                img, img_save_path = self.screen.safe_capture(k=0.99)
                if not self.check_img(img):
                    return
                emitter.emit(DeviceScreenCapturedEvent(img_path=img_save_path, is_camera=False))
            elif "点击" in prediction.transcript:
                # If there is no display, then can not use this feature
                if os.environ.get('DISPLAY', None) is None:
                    return
                img, img_save_path = self.screen.safe_capture(k=0.99)
                if not self.check_img(img):
                    return

                query = ShowUiQuery(query=prediction.transcript, env="web", img_path=img_save_path)
                prediction = self.showui.predict(query)
                logger.debug("ShowUI：" + prediction.model_dump_json())
                action = prediction.actions[0]
                if action.action == "CLICK":
                    import pyautogui
                    logger.info("点击操作已触发。")
                    x, y = action.position[0] * img.width, action.position[1] * img.height
                    pyautogui.moveTo(x, y)
                    pyautogui.click()
            elif "记得" in prediction.transcript:
                query = MilvusQuery(collection_name="history_collection", limit=2, output_fields=['history', 'text'],
                                    query=prediction.transcript)
                result = self.vec_db.search(query)
                memory = result.result[0][0]
                memory = memory.entity["text"]
                logger.debug(f"找到记忆：{memory}")
                self.emit_llm_prediction(f"{memory}\n\n请根据上文回答：{prediction.transcript} \n")
            elif "加载模型" in prediction.transcript:
                file_id = find_file(self.model_manager.get_files(), prediction.transcript)
                file_info = self.model_manager.get_file_by_id(file_id)
                if self.playground:
                    self.playground.load_3d_model(file_info)
            elif "调整模型" in prediction.transcript:
                if self.playground:
                    info = self.playground.get_gameobjects_info()
                    if not info:
                        logger.warning("没有游戏对象信息")
                        return
                    so = model_scale(info, prediction.transcript)
                    self.playground.modify_game_object_scale(so)
            else:
                if self.playground:
                    assert self.custom_agent is not None
                    tool_called = self.custom_agent.run(prediction.transcript)
                    if tool_called:
                        logger.debug("工具已调用。")
                self.emit_llm_prediction(prediction.transcript)
            if self.playground:
                if self.playground.is_connected:
                    self.playground.show_user_input_text(prediction.transcript)
            if self.obs:
                self.obs.subtitle(prediction.transcript, which="user")

        @emitter.on(EventKeyRegistry.LiveStream.DANMAKU)
        def on_danmaku(event: LiveStreamDanmakuEvent):
            text = f"你收到了一条弹幕，用户“{event.danmaku.username}”说：\n{event.danmaku.content}"
            self.emit_llm_prediction(text)

        # @emitter.on(EventKeyRegistry.System.SECOND)
        # async def on_second_danmaku_check(event: SecondEvent):
        #     # Try select danmaku every 5 seconds.
        #     if event.elapsed % 5 == 0:
        #         danmaku = await self.bilibili.select_max_long_one()
        #         if danmaku:
        #             logger.info(f"Selected danmaku: [{danmaku.username}] {danmaku.content}")
        #             text = f"你收到了一条弹幕，用户“{danmaku.username}”说：\n{danmaku.content}"
        #             self.emit_llm_prediction(text)

        @emitter.on(EventKeyRegistry.Device.SCREEN_CAPTURED)
        def on_device_screen_captured(event: DeviceScreenCapturedEvent):
            img_path = event.img_path
            if isinstance(event.img_path, Path):
                img_path = str(event.img_path)

            ocr_prediction = self.ocr.predict(OCRQuery(img_path=img_path))
            # TODO: 0.6 is a hyperparameter that indicates the average confidence of the text contained in the image.
            if avg_confidence(ocr_prediction) > 0.6:
                logger.info("OCR：" + stringify(ocr_prediction.region_results))
                emitter.emit(PipelineOCREvent(prediction=ocr_prediction))
            else:
                img_cap_prediction = self.img_cap.predict(ImgCapQuery(prompt="There", img_path=img_path))
                src_lang = Language.value_of(img_cap_prediction.lang)
                caption = translate(src_lang, self.cur_lang, img_cap_prediction.caption)
                img_cap_prediction.caption = caption
                logger.info("ImgCap：" + caption)
                emitter.emit(PipelineImgCapEvent(prediction=img_cap_prediction))

        def predict_image_modal(images: List[Path]):
            results = []
            for image in images:
                if image.exists():
                    ocr_prediction = self.ocr.predict(OCRQuery(img_path=str(image)))
                    ocr_text = stringify(ocr_prediction.region_results)
                    img_cap_prediction = self.img_cap.predict(ImgCapQuery(prompt="There", img_path=str(image)))
                    img_cap_text = img_cap_prediction.caption
                    results.append({
                        "ocr": ocr_text,
                        "sentiment": img_cap_text
                    })
            return results

        @emitter.on(EventKeyRegistry.QQBot.QQ_MESSAGE)
        def on_qq_message(event: QQMessageEvent):
            if "语音" in event.message:
                prediction = self.emit_llm_prediction(event.message, direct_return=True)
                if prediction is None:
                    logger.warning("LLM 远程服务无响应，将不会发送 QQ 消息。")
                    return
                tts_prompt = self.tts_prompt_manager.default_tts_prompt
                query = TTSQuery(
                    text=prediction.response,
                    text_language="auto",
                    refer_wav_path=tts_prompt.audio_path,
                    prompt_text=tts_prompt.prompt_text,
                    prompt_language=tts_prompt.lang,
                    audio_type="wav"
                )
                prediction = self.tts.predict(query=query)
                file_path = save_audio(prediction.wave_data, prefix="tts")
                self.qq.send_speech(event.group_id, str(file_path))
            elif event.images is not None and len(event.images) > 0:
                result = predict_image_modal(event.images)
                query_text = "你看见群友给你发了张图片，内容是：" + str(result)
                logger.info(f"OCR + ImgCap：{result}")
                prediction = self.emit_llm_prediction(query_text, direct_return=True)
                if prediction is None:
                    logger.warning("LLM 远程服务无响应，将不会发送 QQ 消息。")
                    return
                self.qq.send_plain_message(group_id=event.group_id, receiver_id=event.sender_id,
                                           text=prediction.response)
            else:
                prediction = self.emit_llm_prediction(event.message, direct_return=True)
                if prediction is None:
                    logger.warning("LLM 远程服务无响应，将不会发送 QQ 消息。")
                    return
                self.qq.send_plain_message(group_id=event.group_id, receiver_id=event.sender_id,
                                           text=prediction.response)

        @emitter.on(EventKeyRegistry.Pipeline.OCR)
        def on_pipeline_ocr(event: PipelineOCREvent):
            prediction = event.prediction
            text = "你看见了" + stringify(prediction.region_results) + "\n请总结一下"
            self.emit_llm_prediction(text)

        @emitter.on(EventKeyRegistry.Pipeline.IMG_CAP)
        def on_pipeline_img_cap(event: PipelineImgCapEvent):
            prediction = event.prediction
            text = "你看见了" + prediction.caption
            self.emit_llm_prediction(text)

        @emitter.on(EventKeyRegistry.Pipeline.LLM)
        def llm_query_handler(event: PipelineOutputLLMEvent):
            prediction = event.prediction
            text = prediction.response
            logger.info("LLM：" + text)
            if self.enable_sentiment_analysis:
                sentiment = sentiment_analyse(sentiments=self.tts_prompt_manager.sentiments, text=text)
                tts_prompt = self.tts_prompt_manager.get_tts_prompt(sentiment)
            else:
                tts_prompt = self.tts_prompt_manager.default_tts_prompt
            if self.playground:
                self.playground.add_history(role="assistant", text=text, username=self.bot_name)

            if self.enable_split_by_punc:
                transcripts = split_by_punc(text, self.cur_lang)
                # Note that transcripts may be [] because we can not apply split in some cases.
                if len(transcripts) > 0:
                    for idx, transcript in enumerate(transcripts):
                        self._tts_without_block(tts_prompt, transcript)
            else:
                self._tts_without_block(tts_prompt, text)

        @emitter.on(EventKeyRegistry.System.CONFIG_FILE_MODIFIED)
        def on_config_modified(_: ConfigFileModifiedEvent):
            config = get_config()

        @emitter.on(EventKeyRegistry.Device.SPEAKER_PLAY)
        def on_speaker_play(event: DeviceSpeakerPlayEvent):
            if self.obs is not None:
                assert event.audio_path.exists()
                sample_rate, num_channels, duration = audio_util.get_audio_info(event.audio_path)
                text = self.subtitles_queue.get()
                self.obs.subtitle(text, which="assistant", duration=math_util.clamp(0, 5, duration - 1))

    def _tts_without_block(self, tts_prompt: TTSPrompt, text: str):
        def wrapper():
            query = TTSQuery(
                text=text,
                text_language="auto",
                refer_wav_path=tts_prompt.audio_path,
                prompt_text=tts_prompt.prompt_text,
                prompt_language=tts_prompt.lang,
                audio_type="wav"
            )
            prediction = self.tts.predict(query=query)
            logger.info(f"TTS：{query.text}")

            self.play_tts(PipelineOutputTTSEvent(prediction=prediction, transcript=text))

        # To sync audio playing and subtitle
        self.tts_thread_pool.submit(wrapper)

    def exp_memory(self, text: str, is_filtered: bool, response: str, len_history: int):

        l_max = get_config().character.chat.max_history
        try:
            s = sentiment_score(text)
        except Exception as e:
            logger.exception(e)
            s = 1

        if not is_filtered:
            b = 0
        else:
            b = self.filter.match(response)

        try:
            r = memory_score(response)
        except Exception as e:
            logger.exception(e)
            r = 1
        t_memory = 0.3 * (l_max - len_history) / l_max + 0.2 * s + 0.2 * b + 0.1 * r
        return t_memory > 0.5

    def emit_llm_prediction(self, text, direct_return: bool = False) -> None | LLMPrediction:
        logger.debug("`emit_llm_prediction` 已调用")
        query = LLMQuery(text=text, history=self.llm_prompt_manager.current_history)
        prediction = self.llm.predict(query)

        # Filter applied here
        is_filtered = self.filter.filter(prediction.response)

        if is_filtered:
            logger.warning(f"LLM（已过滤）：{prediction.response}")
            return None

        # Remove \n start
        if prediction.response[0] == '\n':
            prediction.response = prediction.response[1:]

        logger.info(f"当前历史长度：{len(self.llm_prompt_manager.current_history)}")

        if self.enable_exp_memory:
            if self.exp_memory(text, is_filtered, prediction.response, len(prediction.response)):
                self.llm_prompt_manager.reset_history(prediction.history)
        else:
            # If experiment memory disabled, history should be updated for each chat commit.
            self.llm_prompt_manager.reset_history(prediction.history)

        if not direct_return:
            emitter.emit(PipelineOutputLLMEvent(prediction=prediction))
            logger.debug("LLMEvent 已发送。")
        return prediction

    def change_lang(self, lang: Language):
        self.cur_lang = lang.name()
        self.tts_prompt_manager.set_lang(self.cur_lang)

    def check_img(self, img) -> bool:
        if is_image_uniform(img):
            logger.warning("你确定屏幕截图正常吗？画面是全黑的！")
            self.emit_llm_prediction("你忽然什么都看不见了！请向你的开发者求助！")
            return False
        return True

    def save_memory(self):
        start = len(self.llm_prompt_manager.injected_history)
        history = self.llm_prompt_manager.current_history[start:]
        ai_msg = summary_history(history)
        row = InsertRow(id=1, text=ai_msg.content, subject="history")
        insert = MilvusInsert(collection_name="history_collection", texts=[row])
        try:
            insert_res = self.vec_db.insert(insert)
            if insert_res.insert_count == 1:
                logger.info(f"添加历史记忆：{row.text}")
            else:
                logger.warning(f"添加历史记忆失败。")
        except Exception as e:
            logger.warning("Milvus 流水线失败！")

    def play_tts(self, event: PipelineOutputTTSEvent):
        prediction = event.prediction
        text = event.transcript
        self.subtitles_queue.put(text)
        audio_path = save_audio(wave_data=prediction.wave_data, format=AudioFileType(prediction.audio_type),
                                prefix='tts')
        if self.live2d_viewer:
            self.live2d_viewer.sync_lip(audio_path)
        if self.playground:
            if self.playground.is_connected:
                self.playground.play_speech(bot_id=self.bot_id, audio_path=audio_path,
                                            transcript=text, bot_name=self.bot_name)
                logger.debug("远程扬声器入队语音数据")
        else:
            # `playsound(audio_path, block=True)` will block the thread, use `enqueue_sound(audio_path)` instead
            self.speaker.enqueue_sound(audio_path)
            logger.debug("本地扬声器入队语音数据")
