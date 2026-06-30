from pydantic import BaseModel, Field

from myneuro.character.config import CharacterConfig
from myneuro.common.utils.enum_util import try_get_pynput_key_enum_str
from myneuro.pipeline.base.config import PipelineConfig
from myneuro.services.config import ServiceConfig


class SystemConfig(BaseModel):
    default_enable_microphone: bool = Field(default=False,
                                            description="出于安全考虑，默认不开启麦克风。\n"
                                                        "可将其设为 `True` 以启用麦克风")
    microphone_vad_mode: int = Field(default=3,
                                     description="可选，设置语音活动检测(VAD)的灵敏度模式，取值为 0 到 3 的整数。"
                                                 "0 表示最不激进（保留更多非语音），3 表示最激进（过滤掉最多的非语音）。")
    microphone_hotkey: str = Field(default='f8',
                                   description="程序启动时麦克风默认关闭。按一次此热键可在开启和关闭之间切换。\n"
                                               "你可以从以下按键名中选择自己的热键：{} ...".format(
                                       try_get_pynput_key_enum_str()))
    enable_clause_split: bool = Field(default=True,
                                      description='若为 `True`，则在发送给 TTS 服务之前将 LLM 回复拆分为较小的分句。'
                                                  '这样能加快音频生成，降低实时应用的延迟。\n'
                                                  '设为 `False` 则以完整句子为单位发送，语音更自然，但等待时间更长。')
    enable_sentiment_analysis: bool = Field(default=False, description='自动分析情感以选择合适的 TTS 提示音。'
                                                                      '这会增加 token 消耗并因额外处理而带来轻微延迟。')
    enable_intelligent_memory: bool = Field(default=False,
                                            description='🧪 实验性功能：基于情感、相关性和安全性自动对对话历史条目进行评分和过滤。')


class ZerolanLiveRobotConfig(BaseModel):
    pipeline: PipelineConfig = Field(default=PipelineConfig(),
                                     description="流水线配置。\n"
                                                 "流水线是连接 `ZerolanCore` 的关键，\n"
                                                 "通常通过 HTTP 或 HTTPS 请求访问模型并获取模型响应。\n"
                                                 "> [!NOTE] \n"
                                                 "> 1. 至少需要启用 LLMPipeline。\n"
                                                 "> 2. ZerolanCore 是分布式的，可将不同模型部署到不同服务器，只需设置不同的 URL 连接模型。\n"
                                                 "> 3. 如果服务器只能开放一个端口，可尝试使用 [Nginx](https://nginx.org/en/) 转发网络请求。")
    service: ServiceConfig = Field(default=ServiceConfig(),
                                   description="服务配置。\n"
                                               "服务通常在本地开启，\n"
                                               "其他项目的实例与服务建立 WebSocket 或 HTTP 连接，\n"
                                               "服务控制其子项目实例的行为。")
    character: CharacterConfig = Field(default=CharacterConfig(),
                                       description="角色配置。")
    system: SystemConfig = Field(default=SystemConfig(), description="系统配置。")
