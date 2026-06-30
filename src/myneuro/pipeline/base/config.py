from pydantic import BaseModel, Field

from myneuro.pipeline.asr.config import ASRPipelineConfig
from myneuro.pipeline.db.milvus.config import VectorDBConfig
from myneuro.pipeline.imgcap.config import ImgCapPipelineConfig
from myneuro.pipeline.llm.config import LLMPipelineConfig
from myneuro.pipeline.ocr.config import OCRPipelineConfig
from myneuro.pipeline.tts.config import TTSPipelineConfig
from myneuro.pipeline.vidcap.config import VidCapPipelineConfig
from myneuro.pipeline.vla.config import VLAPipelineConfig


class PipelineConfig(BaseModel):
    asr: ASRPipelineConfig = Field(default=ASRPipelineConfig(),
                                   description="自动语音识别(ASR)流水线配置。")
    llm: LLMPipelineConfig = Field(default=LLMPipelineConfig(),
                                   description="大语言模型(LLM)流水线配置。")
    img_cap: ImgCapPipelineConfig = Field(default=ImgCapPipelineConfig(),
                                          description="图像描述(Image Captioning)流水线配置。")
    ocr: OCRPipelineConfig = Field(default=OCRPipelineConfig(),
                                   description="光学字符识别(OCR)流水线配置。")
    vid_cap: VidCapPipelineConfig = Field(default=VidCapPipelineConfig(),
                                          description="视频描述(Video Captioning)流水线配置。")
    tts: TTSPipelineConfig = Field(default=TTSPipelineConfig(),
                                   description="文本转语音(TTS)流水线配置。")
    vla: VLAPipelineConfig = Field(default=VLAPipelineConfig(),
                                   description="视觉语言动作(VLA)流水线配置。")
    vec_db: VectorDBConfig = Field(default=VectorDBConfig(), description="向量数据库配置。")
