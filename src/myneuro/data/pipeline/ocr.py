from typing import List

from pydantic import BaseModel, Field
from myneuro.data.pipeline.abs_data import AbsractImageModelQuery, AbstractModelPrediction


class OCRQuery(AbsractImageModelQuery):
    """
    Query for Optical Character Recognition (OCR) model.

    This class inherits from AbsractImageModelQuery and doesn't have any specific attributes defined.
    """
    pass


class Vector2D(BaseModel):
    """
    Represents a two-dimensional vector.
    """
    x: float = Field(..., description="向量的 x 坐标。")
    y: float = Field(..., description="向量的 y 坐标。")


class Position(BaseModel):
    """
    Represents the position of a region in an image.
    """
    lu: Vector2D = Field(..., description="左上角坐标。")
    ru: Vector2D = Field(..., description="右上角坐标。")
    rd: Vector2D = Field(..., description="右下角坐标。")
    ld: Vector2D = Field(..., description="左下角坐标。")


class RegionResult(BaseModel):
    """
    Represents the result for a specific region in OCR.
    """
    position: Position = Field(..., description="检测区域的位置。")
    content: str = Field(..., description="检测区域的识别文本。")
    confidence: float = Field(..., description="识别置信度。")


class OCRPrediction(AbstractModelPrediction):
    """
    Prediction result for Optical Character Recognition model.
    """
    region_results: List[RegionResult] = Field(..., description="不同区域的识别结果列表。")
