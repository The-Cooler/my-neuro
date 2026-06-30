from pydantic import Field, BaseModel

from myneuro.common.enumerator import BaseEnum
from myneuro.common.utils.enum_util import enum_to_markdown
from myneuro.pipeline.base.base_sync import AbstractPipelineConfig


#######
# TTS #
#######

class TTSModelIdEnum(BaseEnum):
    GPT_SoVITS = "AkagawaTsurunaki/GPT-SoVITS"  # Forked repo
    BaiduTTS = "BaiduTTS"


# Config for BaiduTTS and should
class BaiduTTSConfig(BaseModel):
    api_key: str = Field(default="", description="百度 TTS 服务的 API Key。")
    secret_key: str = Field(default="", description="百度 TTS 服务的 Secret Key。")


# Config for ZerolanCore
class TTSPipelineConfig(AbstractPipelineConfig):
    model_id: TTSModelIdEnum = Field(default=TTSModelIdEnum.GPT_SoVITS,
                                     description=f"用于 TTS 的模型 ID。\n"
                                                 f"{enum_to_markdown(TTSModelIdEnum)}")
    predict_url: str = Field(default="http://127.0.0.1:11000/tts/predict",
                             description="TTS 预测请求的 URL。")
    stream_predict_url: str = Field(default="http://127.0.0.1:11000/tts/stream-predict",
                                    description="TTS 流式预测请求的 URL。")
    baidu_tts_config: BaiduTTSConfig = Field(default=BaiduTTSConfig(),
                                             description=f"百度 TTS 配置。\n"
                                                         f"仅当 `model_id` 设为 `{TTSModelIdEnum.BaiduTTS.value}` 时才需编辑。\n"
                                                         f"详情请参阅[文档](https://cloud.baidu.com/doc/SPEECH/s/mlbxh7xie)。")
