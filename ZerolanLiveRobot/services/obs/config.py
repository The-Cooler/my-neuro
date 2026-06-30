from pydantic import BaseModel, Field


class ObsStudioClientConfig(BaseModel):
    enable: bool = Field(default=True,
                         description="是否启用系统连接 OBS Studio 以控制用于显示字幕的文本组件？")
    uri: str = Field(default="ws://127.0.0.1:4455",
                     description="连接目标 OBS Studio WebSocket 服务器的 URI。\n"
                                 "例如：ws://127.0.0.1:4455")
    password: str = Field(default="<PASSWORD>",
                          description="连接目标 OBS Studio WebSocket 服务器的密码。\n"
                                      "选择 工具 > WebSocket 服务器设置 > 显示连接信息，即可找到服务器密码。")
    assistant_text_comp_name: str = Field(default="AssistantText",
                                          description="`来源` 面板中特定文本(GDI+)输入组件的名称。\n"
                                                      "用于显示 AI 助手的输出文本。")
    #
    user_text_comp_name: str = Field(default="UserText",
                                     description="`来源` 面板中特定文本(GDI+)输入组件的名称。\n"
                                                 "用于显示用户输入文本。")
