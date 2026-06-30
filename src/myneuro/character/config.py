from typing import List

from pydantic import BaseModel, Field

from myneuro.common.enumerator import BaseEnum


class FilterStrategyEnum(BaseEnum):
    Default: str = "default"


class FilterConfig(BaseModel):
    bad_words: List[str] = Field(default=[
        "作为一名人工智能助手",
        "人工智能助手",
        "作为一个人工智能",
        "作为一个AI"
    ], description="需要在对话中过滤掉的词汇列表。")
    strategy: FilterStrategyEnum = Field(FilterStrategyEnum.Default,
                                         description="使用的过滤策略，目前仅支持 'default'。\n"
                                                     "default：只要匹配到该词就会被过滤掉。")


class ChatConfig(BaseModel):
    filter: FilterConfig = Field(FilterConfig(),
                                 description="聊天过滤配置")
    system_prompt: str = Field(
        default="你现在是叫做“<YOUR_BOT_NAME>”的一名猫娘，你的开发者是赤川鹤鸣。我会为你提供语音识别、图像识别、图像理解、语音合成和一系列的 AI 集成功能。你现在正在直播平台上与观众友好交流，请把自己当成一名真正的人类，与观众友好交流。你的话不要太长，控制在50字左右。",
        description="用于引导聊天机器人行为的系统提示词。\n"
                    "通常用于设定角色的定位、背景、行为、性格等。")
    injected_history: List[str] = Field(default=[
        "你叫什么名字？",
        "我是<YOUR_BOT_NAME>，很高兴见到你！",
        "你是谁研发出来的？",
        "我是由赤川鹤鸣（AkagawaTsurunaki）研发的。"
    ],
        description="要注入聊天历史的预定义消息列表。\n"
                    "用于引导对话风格。\n"
                    "此数组必须为偶数个，即必须以 `assistant` 回复的消息结尾。")
    max_history: int = Field(20,
                             description="聊天历史中保留的最大消息数。")


class SpeechConfig(BaseModel):
    is_remote: bool = Field(default=False,
                           description="若设为 `True`，系统将假定 TTS 提示音文件已存在于远程服务器上，"
                                       "因此 `prompts_dir` 无效，不会进行遍历搜索。")
    prompts_dir: str = Field("resources/static/prompts/tts",
                             description="TTS 提示音目录路径（建议使用绝对路径）\n"
                                         "目录中的所有文件必须符合以下文件格式：\n"
                                         "  [语言][情感标签]文本.wav\n"
                                         "例如 `[en][happy] Wow! What a good day today.wav`。\n"
                                         "其中：\n"
                                         "  1. `语言` 仅支持 'zh'、'en'、'ja'；\n"
                                         "  2. `情感标签` 为任意值，只要能被 LLM 区分即可；\n"
                                         "  3. `文本` 是该音频中人声对应的转录文字。")
    prompts: List[str] = Field(default=[],
                               description="若将 `is_remote` 设为 `True`，则必须配置此项！")


class CharacterConfig(BaseModel):
    bot_name: str = Field("<YOUR_BOT_NAME>",
                          description="机器人角色的名字。")
    chat: ChatConfig = Field(ChatConfig(),
                             description="聊天相关设置。")
    speech: SpeechConfig = Field(SpeechConfig(),
                                 description="语音相关设置。")
