from enum import Enum

from pydantic import BaseModel, Field
from myneuro.data.pipeline.abs_data import AbstractModelQuery, AbstractModelPrediction


class RoleEnum(str, Enum):
    """
    The role that made this conversation.
    """
    system = "system"
    user = "user"
    assistant = "assistant"
    function = "function"


class Conversation(BaseModel):
    """
    Message containing information about a conversation.
    Like Langchain Message.
    """
    role: str = Field(default=RoleEnum.user, description="对话角色，参见 `RoleEnum`。")
    content: str = Field(default=None, description="对话内容。")
    metadata: str | None = Field(default=None, description="对话元数据。")


class LLMQuery(AbstractModelQuery):
    """
    Query for Large Language Models.
    """
    text: str = Field(default=None, description="查询内容。")
    history: list[Conversation] = Field(default_factory=list, description="历史对话记录。")


class LLMPrediction(AbstractModelPrediction):
    """
    Prediction for Large Language Models.
    """
    response: str = Field(default=None, description="响应内容。")
    history: list[Conversation] = Field(default_factory=list, description="历史对话记录（包含当前响应）。")
