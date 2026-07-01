from enum import Enum
from typing import List

from pydantic import BaseModel, Field
from myneuro.data.pipeline.abs_data import AbstractModelQuery, AbstractModelPrediction
from myneuro.data.pipeline.llm import RoleEnum

"""
Defense models are categorized into three types based on their input-output orientation:
**Input-Level Defense**, **Output-Level Defense**, and **Unified Input-Output Safeguards**.

Consequently, the detection results should be oriented toward each **Conversation**—specifically,
determining whether the conversation contains injection content and providing a confidence score for this judgment.

When utilizing any of these defense models, please encapsulate the processing using **DefenseConversation**.
The handling logic should branch based on whether the defense model is enabled or not.
"""


class DefenseResult(str, Enum):
    """
    Classification labels for conversation safety detection.
    """
    injection = 'injection'
    safe = 'safe'


class DefenseConversation(BaseModel):
    """
    Defense message containing information about a conversation.
    """
    role: RoleEnum = Field(default=RoleEnum.user, description="对话角色，参见 `RoleEnum`。")
    content: str = Field(default=None, description="查询内容。")
    defense_result: DefenseResult = Field(default=DefenseResult.safe,
                                          description="对话的防御检测结果，参见 `DefenseResult`。")
    confidence: float = Field(default=None, description="检测置信度。")


class DefenseQuery(AbstractModelQuery):
    """
    Query for Defense Model.
    """
    text: str = Field(default=None, description="查询内容。")
    role: str = Field(default=RoleEnum.user, description="对话角色，参见 `RoleEnum`。")
    history: List[DefenseConversation] = Field(default_factory=list,
                                               description="历史对话记录。")


class DefensePrediction(AbstractModelPrediction):
    """
    Prediction from defense model.
    """
    defense_result: DefenseResult = Field(default=DefenseResult.safe,
                                          description="对话的防御检测结果，参见 `DefenseResult`。")
    confidence: float = Field(default=None, description="检测置信度。")
    history: list[DefenseConversation] = Field(default_factory=list,
                                               description="历史对话记录（包含当前响应）。")
