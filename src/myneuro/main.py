import asyncio

from myneuro.bot import MyNeuroBot
from loguru import logger


async def main():
    try:
        bot = MyNeuroBot()
        await bot.start()
        await bot.stop()
    except Exception as e:
        logger.exception(e)
        logger.error("❌️ MyNeuro 异常退出！")


if __name__ == '__main__':
    asyncio.run(main())
