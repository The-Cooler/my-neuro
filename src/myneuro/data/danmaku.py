from pydantic import BaseModel, Field


class Danmaku(BaseModel):
    """
    Represents a danmaku entity from live-streaming.
    """
    uid: str = Field(...,
                     description="发送弹幕的用户唯一标识（取决于平台）。")
    username: str = Field(..., description="发送弹幕的用户名。")
    content: str = Field(..., description="弹幕内容。")
    ts: int = Field(..., description="弹幕发送时间戳。")


class SuperChat(Danmaku):
    """
    Represents a Super Chat message from live-streaming.
    """
    money: str = Field(..., description="用户发送的金额（取决于平台）。")


class Gift(BaseModel):
    uid: str = Field(description="发送者ID。")
    username: str = Field(description="发送者用户名。")
    gift_name: str = Field(description="礼物名称。")
    num: int = Field(description="礼物数量。")
