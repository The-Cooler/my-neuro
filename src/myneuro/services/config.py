from pydantic import BaseModel, Field

from myneuro.services.browser.config import BrowserConfig
from myneuro.services.game.config import GameBridgeConfig
from myneuro.services.live2d.config import Live2DViewerConfig
from myneuro.services.live_stream.config import LiveStreamConfig
from myneuro.services.obs.config import ObsStudioClientConfig
from myneuro.services.playground.config import PlaygroundBridgeConfig
from myneuro.services.playground.res.config import ResourceServerConfig
from myneuro.services.qqbot.config import QQBotServiceConfig


class ServiceConfig(BaseModel):
    res_server: ResourceServerConfig = Field(default=ResourceServerConfig(),
                                             description="资源服务器配置。")
    live_stream: LiveStreamConfig = Field(default=LiveStreamConfig(),
                                          description="直播流服务配置。")
    game: GameBridgeConfig = Field(default=GameBridgeConfig(), description="游戏桥接服务配置。")
    playground: PlaygroundBridgeConfig = Field(default=PlaygroundBridgeConfig(),
                                               description="Playground 桥接服务配置。")
    qqbot: QQBotServiceConfig = Field(default=QQBotServiceConfig(),
                                     description="QQ 机器人桥接服务配置。")
    obs: ObsStudioClientConfig = Field(default=ObsStudioClientConfig(),
                                       description="OBS Studio 客户端配置。")
    browser: BrowserConfig = Field(default=BrowserConfig(), description="浏览器配置。")
    live2d_viewer: Live2DViewerConfig = Field(default=Live2DViewerConfig(),
                                              description="Live2D 查看器服务配置。"
                                                          "[!注意]\n"
                                                          "1. 使用 OBS 捕获窗口时，应使用游戏源，"
                                                          "并启用 `SLI/Cross` 和 `Allow window transparent` 选项，"
                                                          "否则窗口可能无法显示。\n"
                                                          "2. 使用窗口捕获会留下黑色背景。")
