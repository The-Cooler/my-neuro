from pydantic import Field
from myneuro.data.pipeline.abs_data import AbstractModelQuery, AbstractModelPrediction


class ASRQuery(AbstractModelQuery):
    """
    Represents an Auto-Speech-Recognition (ASR) query.
    """
    audio_path: str = Field(default=None, description="音频文件路径。")
    media_type: str = Field(default='wav', description="音频数据格式。")
    sample_rate: int = Field(default=16000, description="音频采样率。")
    channels: int = Field(default=1, description="音频通道数。")


class ASRStreamQuery(AbstractModelQuery):
    """
    Represents an Auto-Speech-Recognition (ASR) stream query.
    """
    is_final: bool = Field(default=False, description="标记是否为最后一帧音频。")
    audio_data: bytes = Field(default=None, description="原始音频数据字节。")
    media_type: str = Field(default='wav', description="音频数据格式。")
    sample_rate: int = Field(default=16000, description="音频采样率。")
    channels: int = Field(default=1, description="音频通道数。")


class ASRPrediction(AbstractModelPrediction):
    """
    Represents an Auto-Speech-Recognition (ASR) result.
    """
    transcript: str = Field(default=None, description="语音转写文本。")
