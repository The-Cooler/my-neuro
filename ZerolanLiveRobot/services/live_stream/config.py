from pydantic import BaseModel, Field


class BilibiliServiceConfig(BaseModel):
    class Credential(BaseModel):
        sessdata: str = Field(default="<SESSDATA>", description="Cookie 中的 `SESSDATA` 值。")
        bili_jct: str = Field(default="<bili_jct>", description="Cookie 中的 `bili_jct` 值。")
        buvid3: str = Field(default="<buvid3>", description="Cookie 中的 `buvid3` 值。")
    enable: bool = Field(default=True,
                         description="是否启用 Bilibili 直播监听。")
    room_id: int = Field(default=-1,
                         description="Bilibili 房间号。\n"
                                     "注意：必须为正整数。")
    credential: Credential = Field(default=Credential(),
                                   description="你的 Bilibili 凭据。\n"
                                               "获取方式：[获取 Credential 类所需信息](https://nemo2011.github.io/bilibili-api/#/get-credential)")


class TwitchServiceConfig(BaseModel):
    enable: bool = Field(default=True,
                         description="是否启用 Twitch 直播监听。")
    channel_id: str = Field(default="<CHANNEL_ID>",
                            description="你的 Twitch 频道 ID。")
    app_id: str = Field(default="<APP_ID>",
                        description="你的 Twitch 应用 ID。")
    app_secret: str | None = Field(default=None,
                                   description="你的 Twitch 应用密钥。\n"
                                               "如果仅使用用户认证，可将其留空（`null`）。\n"
                                               "获取方式：[Twitch Developers - Authentication](https://dev.twitch.tv/docs/authentication/)")


class YoutubeServiceConfig(BaseModel):
    enable: bool = Field(default=True,
                         description="是否启用 YouTube 直播监听。")
    token: str = Field(default="<YOUTUBE_TOKEN>",
                       description="GCloud auth print-access-token 获取的访问令牌。\n"
                                   "获取方式：[Obtaining authorization credentials](https://developers.google.cn/youtube/registering_an_application?hl=en)")


class LiveStreamConfig(BaseModel):
    enable: bool = Field(default=True,
                         description="是否启用直播监听。")
    bilibili: BilibiliServiceConfig = Field(default=BilibiliServiceConfig(),
                                            description="连接 Bilibili 直播服务器的配置")
    twitch: TwitchServiceConfig = Field(default=TwitchServiceConfig(),
                                        description="连接 Twitch 直播服务器的配置")
    youtube: YoutubeServiceConfig = Field(default=TwitchServiceConfig(),
                                          description="连接 YouTube 直播服务器的配置")
