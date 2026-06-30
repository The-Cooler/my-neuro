from pydantic import Field

from myneuro.common.enumerator import BaseEnum
from myneuro.common.utils.enum_util import enum_to_markdown
from myneuro.pipeline.base.base_sync import AbstractPipelineConfig


#######
# OCR #
#######

class OCRModelIdEnum(BaseEnum):
    PaddleOCR = 'paddlepaddle/PaddleOCR'


class OCRPipelineConfig(AbstractPipelineConfig):
    model_id: OCRModelIdEnum = Field(default=OCRModelIdEnum.PaddleOCR,
                                     description=f"用于 OCR 的模型 ID。\n"
                                                 f"{enum_to_markdown(OCRModelIdEnum)}")
    predict_url: str = Field(default="http://127.0.0.1:11000/ocr/predict",
                             description="OCR 预测请求的 URL。")
    stream_predict_url: str = Field(default="http://127.0.0.1:11000/ocr/stream-predict",
                                    description="OCR 流式预测请求的 URL。")
