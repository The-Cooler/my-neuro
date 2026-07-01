from uuid import uuid4

from pydantic import BaseModel, Field


class AbstractModelQuery(BaseModel):
    """
    Abstract base class representing a model query request.

    This class provides a basic structure for creating model query requests. It includes a unique identifier for the query, which is automatically generated using UUID.

    [!Note]
        The `id` field is automatically generated if not explicitly provided. This ensures that each query has a unique identifier.
    """
    id: str = Field(default=str(uuid4()), description="模型请求的唯一标识ID。")


class AbstractModelPrediction(BaseModel):
    """
    Abstract base class representing a model prediction response.

    This class provides a basic structure for creating model prediction responses. It includes a unique identifier for the prediction, which is automatically generated using UUID.

    [!Note]
        The `id` field is automatically generated if not explicitly provided. This ensures that each query has a unique identifier.
    """
    id: str = Field(default=str(uuid4()), description="模型响应的唯一标识ID。")


class AbsractImageModelQuery(AbstractModelQuery):
    """
    Abstract class representing an image model query request.

    This class extends the `AbstractModelQuery` class and adds an `img_path` attribute to specify the image path. The image path can be a local file path or a remote file path.
    """
    img_path: str | None = Field(default=None, description="图片路径。\n"
                                                           "注意：\n"
                                                           "1. 如果 `image_path` 在本地存在，将自动读取为二进制流。\n"
                                                           "2. 如果 `image_path` 在本地不存在，则假定其存在于远程机器（服务器等）上。\n")
