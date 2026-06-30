from pydantic import Field

from myneuro.common.enumerator import BaseEnum
from myneuro.common.utils.enum_util import enum_to_markdown
from myneuro.pipeline.base.base_sync import AbstractPipelineConfig


##########
# ImgCap #
##########

class ImgCapModelIdEnum(BaseEnum):
    Blip = 'Salesforce/blip-image-captioning-large'


class ImgCapPipelineConfig(AbstractPipelineConfig):
    model_id: ImgCapModelIdEnum = Field(default=ImgCapModelIdEnum.Blip,
                                        description=f"用于图像描述的模型 ID。"
                                                    f"\n{enum_to_markdown(ImgCapModelIdEnum)}")
    predict_url: str = Field(default="http://127.0.0.1:11000/img-cap/predict",
                             description="图像描述预测请求的 URL。")
    stream_predict_url: str = Field(default="http://127.0.0.1:11000/img-cap/stream-predict",
                                    description="图像描述流式预测请求的 URL。")
