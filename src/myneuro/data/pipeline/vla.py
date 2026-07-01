from typing import Literal, List, Union

from pydantic import BaseModel, Field

from myneuro.data.pipeline.abs_data import AbsractImageModelQuery, AbstractModelPrediction


class PhoneAction(BaseModel):
    """
    Represents an action to be performed on a phone environment.
    """
    env: str = Field("phone", frozen=True, description="执行操作的环境。")
    action: Literal['INPUT', 'SWIPE', 'TAP', 'ANSWER', 'ENTER'] = Field(..., description="要执行的操作类型。")
    value: str | None = Field(None, description="操作关联的值（可选）。")
    position: List[float] | None = Field(None, description="操作的坐标位置（可选）。")


class WebAction(BaseModel):
    """
    Represents an action to be performed on a web environment.
    """
    env: str = Field("web", frozen=True, description="执行操作的环境。")
    action: Literal['CLICK', 'INPUT', 'SELECT', 'HOVER', 'ANSWER', 'ENTER', 'SCROLL', 'SELECT_TEXT', 'COPY'] = Field(..., description="要执行的操作类型。")
    value: str | None = Field(None, description="操作关联的值（可选）。")
    position: List[float] | None = Field(None, description="操作的坐标位置（可选）。")


class ShowUiQuery(AbsractImageModelQuery):
    """
    Represents a query for the Show UI model.
    """
    query: str = Field(..., description="主查询字符串。")
    env: Literal["web", "phone"] | None = Field(None, description="查询环境（可选）。")
    system_prompt: str | None = Field(None, description="查询的系统提示词（可选，None 表示使用默认系统提示词）。")
    history: List[Union[WebAction, PhoneAction]] = Field([], description="已执行的操作历史。")


class ShowUiPrediction(AbstractModelPrediction):
    """
    Represents a prediction result from the Show UI model.
    """
    actions: List[Union[WebAction, PhoneAction]] = Field(..., description="模型预测的操作列表。")
