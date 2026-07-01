from enum import Enum

from pydantic import BaseModel, Field


class AppStatusEnum(str, Enum):
    """
    Enum representing the possible statuses of an application.
    """
    RUNNING = "running"
    STOPPED = "stopped"
    INITIALIZING = "initializing"
    UNKNOWN = "unknown"


class ServiceState(BaseModel):
    """
    Represents the state of a service.
    """
    state: str = Field(..., description="服务当前状态。")
    msg: str = Field(..., description="服务状态的描述消息。")


class AppStatus(BaseModel):
    """
    Represents the status of an application.
    """
    status: AppStatusEnum = Field(..., description="应用当前状态。")
