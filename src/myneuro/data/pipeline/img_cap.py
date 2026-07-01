from pydantic import Field
from myneuro.data.pipeline.abs_data import AbsractImageModelQuery, AbstractModelPrediction


class ImgCapQuery(AbsractImageModelQuery):
    """
    Query for image captioning model.
    """
    prompt: str = Field(default="描述这张图片", description="生成图片描述的提示词。")


class ImgCapPrediction(AbstractModelPrediction):
    """
    Prediction for image captioning model.
    """
    caption: str = Field(default=None, description="图片描述结果。")
    lang: str = Field(default='en', description="图片描述语言（取决于模型）。")
