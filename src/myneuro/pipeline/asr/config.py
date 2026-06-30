from pydantic import Field, BaseModel

from myneuro.common.enumerator import BaseEnum
from myneuro.common.utils.enum_util import enum_to_markdown
from myneuro.pipeline.base.base_sync import AbstractPipelineConfig


#######
# ASR #
#######

class AudioFormatEnum(BaseEnum):
    Float32: str = "float32"


class ASRModelIdEnum(BaseEnum):
    Paraformer = "iic/speech_paraformer_asr_nat-zh-cn-16k-common-vocab8358-tensorflow1"
    KotobaWhisper = 'kotoba-tech/kotoba-whisper-v2.0'
    BaiduASR = "BaiduASR"
    WhisperASR = "WhisperASR"


class BaiduASRConfig(BaseModel):
    api_key: str = Field(default="", description="百度 ASR 服务的 API Key。")
    secret_key: str = Field(default="", description="百度 ASR 服务的 Secret Key。")


class WhisperASRConfig(BaseModel):
    api_key: str = Field(default="", description="OpenAI/Whisper ASR 服务的 API Key。")
    api_url: str = Field(default="https://api.openai.com/v1/audio/transcriptions",
                         description="Whisper ASR 服务的 API URL。默认：https://api.openai.com/v1/audio/transcriptions")
    model: str = Field(default="whisper-1", description="要使用的模型 ID。目前仅提供 whisper-1。")
    language: str | None = Field(default=None, description="输入音频的语言，ISO-639-1 格式。可选，但能提高识别准确率。")
    prompt: str | None = Field(default=None, description="可选的提示文本，用于引导模型的风格或延续之前的音频片段。")
    temperature: float = Field(default=0.0, description="采样温度，取值 0 到 1。值越高输出越随机。")
    response_format: str = Field(default="json", description="转录输出的格式。可选：json, text, srt, verbose_json, vtt")


class ASRPipelineConfig(AbstractPipelineConfig):
    sample_rate: int = Field(16000, description="音频输入的采样率。")
    channels: int = Field(1, description="音频声道数。")
    format: AudioFormatEnum = Field(AudioFormatEnum.Float32,
                                    description=f"音频数据的格式。{enum_to_markdown(AudioFormatEnum)}")
    model_id: ASRModelIdEnum = Field(default=ASRModelIdEnum.Paraformer,
                                     description=f"用于 ASR 的模型 ID。\n{enum_to_markdown(ASRModelIdEnum)}")
    predict_url: str = Field(default="http://127.0.0.1:11000/asr/predict",
                             description="ASR 预测请求的 URL。")
    stream_predict_url: str = Field(default="http://127.0.0.1:11000/asr/stream-predict",
                                    description="ASR 流式预测请求的 URL。")
    baidu_asr_config: BaiduASRConfig = Field(default=BaiduASRConfig(), description="百度 ASR 配置。"
                                                                                   f"仅当 `model_id` 设为 `{ASRModelIdEnum.BaiduASR.value}` 时才需编辑。\n"
                                                                                   f"详情请参阅[文档](https://cloud.baidu.com/doc/SPEECH/s/qlcirqhz0)。")
    whisper_asr_config: WhisperASRConfig = Field(default=WhisperASRConfig(), description="Whisper ASR 配置。"
                                                                                        f"仅当 `model_id` 设为 `{ASRModelIdEnum.WhisperASR.value}` 时才需编辑。\n"
                                                                                        f"详情请参阅[文档](https://zhizengzeng.com/docs/audio)。")
