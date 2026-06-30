from pydantic import BaseModel, Field

from myneuro.common.enumerator import BaseEnum
from myneuro.common.utils.enum_util import enum_to_markdown


class DisplayModeEnum(BaseEnum):
    AR: str = "ar"
    Live2D: str = "live2D"


class PlaygroundBridgeConfig(BaseModel):
    enable: bool = Field(default=True,
                         description="是否启用 PlaygroundBridge WebSocket 服务器。")
    host: str = Field(default="0.0.0.0",
                      description="PlaygroundBridge 服务器的主机地址。")
    port: int = Field(default=11013,
                      description="PlaygroundBridge 服务器的端口号。")
    mode: DisplayModeEnum = Field(default=DisplayModeEnum.Live2D,
                                  description=f"客户端的显示模式。{enum_to_markdown(DisplayModeEnum)}")
    bot_id: str = Field(default=f"<BOT_ID>",
                        description="机器人的 ID。\n"
                                    "可设为任意值。")
    model_dir: str = Field(default="./resources/static/models/live2d/<YOUR_LIVE2D_DIR>",
                           description="模型目录的路径。")
