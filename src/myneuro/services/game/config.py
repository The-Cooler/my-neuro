from enum import unique

from pydantic import BaseModel, Field

from myneuro.common.enumerator import BaseEnum
from myneuro.common.utils.enum_util import enum_to_markdown


@unique
class PlatformEnum(BaseEnum):
    Minecraft: str = "minecraft"


class GameBridgeConfig(BaseModel):
    enable: bool = Field(True, description="是否启用 GameBridge。")
    host: str = Field("127.0.0.1", description="GameBridge 服务的主机地址。")
    port: int = Field(11007, description="GameBridge 服务的端口号。")
    platform: PlatformEnum = Field(PlatformEnum.Minecraft,
                                   description=f"要连接的平台。{enum_to_markdown(PlatformEnum)}")
