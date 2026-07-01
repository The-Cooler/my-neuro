from pydantic import BaseModel, Field


class TTSPrompt(BaseModel):
    """
    Represents a Text-to-Speech (TTS) prompt.
    """
    audio_path: str = Field(..., description="音频文件路径。")
    lang: str = Field(..., description="TTS 输出的语言枚举值，使用枚举类 `Language`。")
    sentiment: str = Field(..., description="输入文本的情感标签。")
    prompt_text: str = Field(..., description="要转换为语音的文本。")
