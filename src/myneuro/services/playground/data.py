"""
API documents will be generated from here.

We define that:
    Request is the data object send from client to server.
    Response is the data object send from server to client.
This is not defined by who is the sender or who is the receiver, please note.
"""
from enum import Enum
from typing import List

from pydantic import BaseModel, Field

from myneuro.common.utils.enum_util import enum_members_to_list


class PlaySpeechResponse(BaseModel):
    bot_id: str = Field(description="机器人的唯一标识符。")
    bot_display_name: str = Field(description="机器人的显示名称。")
    file_id: str = Field(description="要播放的音频文件的端点。\n"
                                                     "注意：需要与类似 `http://127.0.0.1` 的地址组合使用")
    transcript: str = Field(description="音频的文字转录。")
    audio_type: str = Field(description="音频的类型。\n"
                                        "支持：wav、ogg。")
    sample_rate: int = Field(description="音频的采样率（Hz）。")
    channels: int = Field(description="音频声道数（如 1 为单声道，2 为立体声）。")
    duration: float = Field(description="音频的时长（秒）。")


class LoadLive2DModelResponse(BaseModel):
    bot_id: str = Field(description="机器人的唯一标识符。")
    bot_display_name: str = Field(description="机器人的显示名称。")
    model_file_id: str = Field(description="Live2D 模型文件的端点。\n"
                                                     "注意：需要与类似 `http://127.0.0.1` 的地址组合使用")


class FileType(str, Enum):
    ZIP = "zip"
    GLB = "glb"
    GLTF = "gltf"
    FBX = "fbx"
    NONE = "none"


class FileInfo(BaseModel):
    file_id: str = Field(description="文件的唯一标识符。")
    uri: str = Field(description="文件的 URI。")
    file_type: FileType = Field(description="文件的类型（如图片、视频、音频、文档）。")
    origin_file_name: str = Field(description="文件上传时的原始名称。")
    file_name: str = Field(description="文件处理或存储后的当前名称。")
    file_size: int = Field(description="文件大小（字节）。")


class Position(BaseModel):
    x: float = Field(description="x 坐标")
    y: float = Field(description="y 坐标")
    z: float = Field(description="z 坐标")


class Transform(BaseModel):
    scale: float = Field(description="游戏对象的缩放比例")
    position: Position = Field(description="游戏对象的位置")


class GameObject(BaseModel):
    instance_id: int = Field(description="游戏对象实例的唯一标识符。")
    game_object_name: str = Field(description="游戏对象的名称。")
    transform: Transform = Field(description="游戏对象的变换数据（位置、旋转、缩放）。")


class ScaleOperationResponse(BaseModel):
    instance_id: int = Field(description="被缩放的游戏对象实例的唯一标识符。")
    target_scale: float = Field(description="应用于游戏对象的目标缩放值。")


class BuiltinGameObjectType(str, Enum):
    CUBE = "cube"
    SPHERE = "sphere"


class CreateGameObjectResponse(BaseModel):
    instance_id: int = Field(description="游戏对象实例的 ID")
    game_object_name: str = Field(description="游戏对象的名称")
    object_type: BuiltinGameObjectType = Field(
        description=f"游戏对象的类型，只能是 {enum_members_to_list(BuiltinGameObjectType)} 之一")
    color: str = Field(description='游戏对象的颜色，十六进制格式："#000000"')
    transform: Transform = Field(description="游戏对象的变换信息")


class ShowUserTextInputResponse(BaseModel):
    text: str = Field(description="需要显示的用户文本输入（来自 ASR 的转录结果）。")


class ServerHello(BaseModel):
    ws_port: int = Field(description="ZerolanPlayground WebSocket 服务器的端口号。")
    res_port: int = Field(description="资源 HTTP 服务器的端口号。")


class AddChatHistory(BaseModel):
    role: str = Field(description="与历史条目关联的角色。\n"
                                  "`user`：来自 ASR 的用户文本。\n"
                                  "`assistant`：来自 LLM 的助手文本。\n"
                                  "`system`：系统信息、警告、错误等。\n")
    text: str = Field(description="聊天消息的文本内容。")
    username: str = Field(description="创建该聊天消息的用户名。")


class SelectionItem(BaseModel):
    id: int = Field(description="选择项的唯一标识符。")
    interactive: bool = Field(description="该选择项是否可交互。")
    text: str = Field(description="选择项的内容。")
    img_id: str | None = Field(None, description="选择项中图片的 ID。")


class ShowTopMenu(BaseModel):
    uuid: str = Field(description="选择组的唯一标识符。")
    items: List[SelectionItem] = Field(description="选择组，包含所有选择项。")
    destroy_last: bool = Field(default=True,
                               description="是否在显示当前选项组之前销毁上一个选项组。")


class Arg_MenuItem(BaseModel):
    img_path: str | None
    text: str | None
    interactive: bool = True
