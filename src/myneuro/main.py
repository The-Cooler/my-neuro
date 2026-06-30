import asyncio

from myneuro.bot import ZerolanLiveRobot
from loguru import logger


async def main():
    try:
        bot = ZerolanLiveRobot()
        await bot.start()
        await bot.stop()
    except Exception as e:
        logger.exception(e)
        logger.error("❌️ Zerolan Live Robot 异常退出！")


if __name__ == '__main__':
    asyncio.run(main())
