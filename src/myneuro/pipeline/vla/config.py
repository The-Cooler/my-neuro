from pydantic import BaseModel, Field

from myneuro.common.enumerator import BaseEnum
from myneuro.pipeline.vla.showui.config import ShowUIConfig


class VLAModelIdEnum(BaseEnum):
    ShowUI: str = "howlab/ShowUI-2B"


class VLAPipelineConfig(BaseModel):
    showui: ShowUIConfig = Field(default=ShowUIConfig(), description="ShowUI 组件配置。")
    enable: bool = Field(default=True, description="是否启用视觉语言动作(VLA)流水线。")
