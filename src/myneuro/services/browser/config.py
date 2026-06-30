from pydantic import BaseModel, Field

from myneuro.common.enumerator import BaseEnum
from myneuro.common.utils.enum_util import enum_to_markdown


class SeleniumDriverEnum(BaseEnum):
    Firefox: str = "Firefox"


class BrowserConfig(BaseModel):
    enable: bool = Field(default=True, description="是否启用 Selenium 控制浏览器？\n"
                                                   "警告：VLA 可能会操控你的鼠标光标和使用键盘！")
    profile_dir: str | None = Field(default=None,
                                    description="浏览器配置文件目录。\n"
                                                "以确保在 Selenium 控制下，\n"
                                                "你的账户登录等信息不会丢失。若值为 'null'，\n"
                                                "程序将自动检测位置（仅限 Windows）。")
    driver: SeleniumDriverEnum = Field(default=SeleniumDriverEnum.Firefox,
                                       description="浏览器驱动，用于 Selenium。\n"
                                                   f"{enum_to_markdown(SeleniumDriverEnum)}")
