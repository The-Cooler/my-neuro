from typing import List

from pydantic import BaseModel, Field


class QQBotServiceConfig(BaseModel):
    enable: bool = Field(True, description="是否启用 QQ 机器人服务。")
    qq_num: str = Field(-1, description="机器人的 QQ 号。")
    ws_uri: str = Field("ws://127.0.0.1:3033", description="连接 NapCat 的 WebSocket URI。")
    ws_token: str = Field("", description="该 WebSocket 服务器的 Token。")
    groups: List[str] = Field([], description="群聊列表。")
    friends: List[str] = Field([], description="好友列表。")
    root: str = Field(-1, description="Root 用户（主人）。")


