from pydantic import Field

from myneuro.common.enumerator import BaseEnum
from myneuro.common.utils.enum_util import enum_to_markdown
from myneuro.pipeline.base.base_sync import AbstractPipelineConfig


#######
# LLM #
#######

class LLMModelIdEnum(BaseEnum):
    DeepSeekAPI: str = "deepseek-chat"
    KimiAPI: str = "moonshot-v1-8k"
    DoubaoAPI: str = "doubao-seed-1-6-flash-250715"

    ChatGLM3_6B: str = "THUDM/chatglm3-6b"
    GLM4: str = "THUDM/GLM-4"
    Qwen_7B_Chat: str = "Qwen/Qwen-7B-Chat"
    Shisa_7b_V1: str = "augmxnt/shisa-7b-v1"
    Yi_6B_Chat: str = "01-ai/Yi-6B-Chat"
    DeepSeek_R1_Distill: str = "deepseek-ai/DeepSeek-R1-Distill-Llama-8B"


class LLMPipelineConfig(AbstractPipelineConfig):
    api_key: str | None = Field(default=None, description="访问 LLM 服务的 API 密钥。\n"
                                                          "支持 Kimi API：\n"
                                                          "参考：https://platform.moonshot.cn/docs/guide/start-using-kimi-api \n"
                                                          "支持 Deepseek API：\n"
                                                          "参考：https://api-docs.deepseek.com/zh-cn/")
    openai_format: bool = Field(default=False, description="输出格式是否兼容 OpenAI。\n"
                                                           f"注意：使用 `{LLMModelIdEnum.DeepSeekAPI}` 或 {LLMModelIdEnum.KimiAPI} 时，请设为 `true`。")
    model_id: LLMModelIdEnum = Field(default=LLMModelIdEnum.GLM4,
                                     description=f"用于 LLM 的模型 ID。\n{enum_to_markdown(LLMModelIdEnum)}")
    predict_url: str = Field(default="http://127.0.0.1:11000/llm/predict",
                             description="LLM 预测请求的 URL。")
    stream_predict_url: str = Field(default="http://127.0.0.1:11000/llm/stream-predict",
                                    description="LLM 流式预测请求的 URL。")
