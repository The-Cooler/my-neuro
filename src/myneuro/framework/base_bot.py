from loguru import logger

from myneuro.framework.context import ZerolanLiveRobotContext
from myneuro.manager.config_manager import get_config
from myneuro.pipeline.asr.asr_async import ASRAsyncPipeline
from myneuro.pipeline.asr.asr_sync import ASRSyncPipeline
from myneuro.pipeline.db.milvus.milvus_async import MilvusAsyncPipeline
from myneuro.pipeline.db.milvus.milvus_sync import MilvusSyncPipeline
from myneuro.pipeline.imgcap.imgcap_async import ImgCapAsyncPipeline
from myneuro.pipeline.imgcap.imgcap_sync import ImgCapSyncPipeline
from myneuro.pipeline.llm.llm_async import LLMAsyncPipeline
from myneuro.pipeline.llm.llm_sync import LLMSyncPipeline
from myneuro.pipeline.ocr.ocr_async import OCRAsyncPipeline
from myneuro.pipeline.ocr.ocr_sync import OCRSyncPipeline
from myneuro.pipeline.tts.tts_async import TTSAsyncPipeline
from myneuro.pipeline.tts.tts_sync import TTSSyncPipeline
from myneuro.pipeline.vidcap.vidcap_async import VidCapAsyncPipeline
from myneuro.pipeline.vidcap.vidcap_sync import VidCapSyncPipeline
from myneuro.pipeline.vla.showui.showui_async import ShowUIAsyncPipeline
from myneuro.pipeline.vla.showui.showui_sync import ShowUISyncPipeline


class BaseBot(ZerolanLiveRobotContext):
    def __init__(self):
        super().__init__()

    def reload_pipeline(self):
        config = get_config()

        # ASR Pipeline
        if self.asr is not None:
            if isinstance(self.asr, ASRSyncPipeline):
                self.asr = ASRSyncPipeline(config.pipeline.asr)
            elif isinstance(self.asr, ASRAsyncPipeline):
                self.asr = ASRAsyncPipeline(config.pipeline.asr)
            else:
                logger.error(f"不支持的流水线类型：{type(self.asr)}")
        else:
            logger.warning("ASR 流水线尚未建立，将不会重新加载。")

        # Vector Database Pipeline
        if self.vec_db is not None:
            if isinstance(self.vec_db, MilvusSyncPipeline):
                self.vec_db = MilvusSyncPipeline(config.pipeline.vec_db.milvus)
            elif isinstance(self.vec_db, MilvusAsyncPipeline):
                self.vec_db = MilvusAsyncPipeline(config.pipeline.vec_db.milvus)
            else:
                logger.error(f"不支持的流水线类型：{type(self.vec_db)}")
        else:
            logger.warning("向量数据库流水线尚未建立，将不会重新加载。")

        # Image Captioning Pipeline
        if self.img_cap is not None:
            if isinstance(self.img_cap, ImgCapSyncPipeline):
                self.img_cap = ImgCapSyncPipeline(config.pipeline.img_cap)
            elif isinstance(self.img_cap, ImgCapAsyncPipeline):
                self.img_cap = ImgCapAsyncPipeline(config.pipeline.img_cap)
            else:
                logger.error(f"不支持的流水线类型：{type(self.img_cap)}")
        else:
            logger.warning("图像描述流水线尚未建立，将不会重新加载。")

        # LLM Pipeline
        if self.llm is not None:
            if isinstance(self.llm, LLMSyncPipeline):
                self.llm = LLMSyncPipeline(config.pipeline.llm)
            elif isinstance(self.llm, LLMAsyncPipeline):
                self.llm = LLMAsyncPipeline(config.pipeline.llm)
            else:
                logger.error(f"不支持的流水线类型：{type(self.llm)}")
        else:
            logger.warning("LLM 流水线尚未建立，将不会重新加载。")

        # OCR Pipeline
        if self.ocr is not None:
            if isinstance(self.ocr, OCRSyncPipeline):
                self.ocr = OCRSyncPipeline(config.pipeline.ocr)
            elif isinstance(self.ocr, OCRAsyncPipeline):
                self.ocr = OCRAsyncPipeline(config.pipeline.ocr)
            else:
                logger.error(f"不支持的流水线类型：{type(self.ocr)}")
        else:
            logger.warning("OCR 流水线尚未建立，将不会重新加载。")

        # TTS Pipeline
        if self.tts is not None:
            if isinstance(self.tts, TTSSyncPipeline):
                self.tts = TTSSyncPipeline(config.pipeline.tts)
            elif isinstance(self.tts, TTSAsyncPipeline):
                self.tts = TTSAsyncPipeline(config.pipeline.tts)
            else:
                logger.error(f"不支持的流水线类型：{type(self.tts)}")
        else:
            logger.warning("TTS 流水线尚未建立，将不会重新加载。")

        # Video Captioning Pipeline
        if self.vid_cap is not None:
            if isinstance(self.vid_cap, VidCapSyncPipeline):
                self.vid_cap = VidCapSyncPipeline(config.pipeline.vid_cap)
            elif isinstance(self.vid_cap, VidCapAsyncPipeline):
                self.vid_cap = VidCapAsyncPipeline(config.pipeline.vid_cap)
            else:
                logger.error(f"不支持的流水线类型：{type(self.vid_cap)}")
        else:
            logger.warning("视频描述流水线尚未建立，将不会重新加载。")

        # Show UI Pipeline
        if self.showui is not None:
            if isinstance(self.showui, ShowUISyncPipeline):
                self.showui = ShowUISyncPipeline(config.pipeline.showui)
            elif isinstance(self.showui, ShowUIAsyncPipeline):
                self.showui = ShowUIAsyncPipeline(config.pipeline.showui)
            else:
                logger.error(f"不支持的流水线类型：{type(self.showui)}")
        else:
            logger.warning("ShowUI 流水线尚未建立，将不会重新加载。")

        logger.info("流水线已重新加载。")

    def reload_device(self):
        config = get_config()

        # Microphone
        if self.mic is not None:
            if config.system.default_enable_microphone:
                self.mic.resume()
            else:
                self.mic.pause()
        else:
            logger.info("未找到麦克风，将不会重新加载。")
