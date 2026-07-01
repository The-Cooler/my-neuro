from pydantic import Field
from myneuro.data.pipeline.abs_data import AbstractModelQuery, AbstractModelPrediction


class VidCapQuery(AbstractModelQuery):
    """
    Query for video captioning model.
    """
    vid_path: str = Field(..., description="视频文件路径。")


class VidCapPrediction(AbstractModelPrediction):
    """
    Prediction result for video captioning model.
    """
    caption: str = Field(..., description="视频描述结果。")
    lang: str = Field(default="zh", description="视频描述语言（取决于模型）。")
