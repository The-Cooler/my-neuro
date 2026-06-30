from pydantic import BaseModel, Field


class Live2DViewerConfig(BaseModel):
    enable: bool = Field(default=True,
                         description="是否启用 Live2D 查看器？")
    model3_json_file: str = Field(default="./resources/static/models/live2d", description="`xxx.model3.json` 文件路径")
    auto_lip_sync: bool = Field(default=True, description="自动唇形同步。")
    auto_blink: bool = Field(default=True, description="自动眨眼。")
    auto_breath: bool = Field(default=True, description="自动呼吸。")
    win_height: int = Field(default=960, description="窗口高度。")
    win_width: int = Field(default=960, description="窗口宽度。")
