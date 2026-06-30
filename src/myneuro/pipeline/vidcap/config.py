from pydantic import Field

from myneuro.common.enumerator import BaseEnum
from myneuro.common.utils.enum_util import enum_to_markdown
from myneuro.pipeline.base.base_sync import AbstractPipelineConfig


##########
# VidCap #
##########

class VidCapModelIdEnum(BaseEnum):
    Hitea = 'iic/multi-modal_hitea_video-captioning_base_en'


class VidCapPipelineConfig(AbstractPipelineConfig):
    model_id: VidCapModelIdEnum = Field(default=VidCapModelIdEnum.Hitea,
                                        description=f"用于视频描述的模型 ID。\n"
                                                    f"{enum_to_markdown(VidCapModelIdEnum)}")
    predict_url: str = Field(default="http://127.0.0.1:11000/vid_cap/predict",
                             description="视频描述预测请求的 URL。")
    stream_predict_url: str = Field(default="http://127.0.0.1:11000/vid-cap/stream-predict",
                                    description="视频描述流式预测请求的 URL。")
