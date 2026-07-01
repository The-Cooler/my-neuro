from typing import TypeVar

from pydantic import BaseModel, Field

T = TypeVar('T')


class ZerolanProtocol(BaseModel):
    """
    Represents a message following the Zerolan protocol.
    """
    protocol: str = Field("ZerolanProtocol", description="协议名称。")
    version: str = Field("1.1", description="协议版本。")
    message: str = Field(..., description="描述消息。")
    action: str = Field(..., description="消息关联的操作。")
    code: int = Field(..., description="状态码。")
    data: T = Field(..., description="数据负载，可以是任意类型。")
