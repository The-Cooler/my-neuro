from pydantic import Field

from myneuro.pipeline.base.base_sync import AbstractPipelineConfig


#######
# VLA #
#######

class ShowUIConfig(AbstractPipelineConfig):
    model_id: str = Field(default="showlab/ShowUI-2B", description="用于 UI 的模型 ID。", frozen=True)
    predict_url: str = Field(default="http://127.0.0.1:11000/vla/showui/predict",
                             description="UI 预测请求的 URL。")
    stream_predict_url: str = Field(default="http://127.0.0.1:11000/vla/showui/stream-predict",
                                    description="UI 流式预测请求的 URL。")
