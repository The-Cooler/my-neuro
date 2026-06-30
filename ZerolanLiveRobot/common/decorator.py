import threading
from functools import wraps

from loguru import logger


def log_init(service_name: str):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            ret = func(*args, **kwargs)
            logger.info(f"{service_name} 已初始化。")
            return ret

        return wrapper

    return decorator


def log_start(service_name: str):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            logger.info(f"{service_name} 正在启动...")
            ret = func(*args, **kwargs)
            logger.info(f"{service_name} 已退出。")
            return ret

        return wrapper

    return decorator


def log_stop(service_name: str):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            logger.info(f"{service_name} 正在停止...")
            ret = func(*args, **kwargs)
            logger.info(f"{service_name} 已停止。")
            return ret

        return wrapper

    return decorator


def log_run_time(time_limit=10):
    """
    装饰器：对函数进行实时计时，运行时间超过指定限制时实时打印警告。

    Args:
        time_limit (int): 时间限制（秒），默认为5秒。
    """

    def decorator(func):
        def wrapper(*args, **kwargs):
            import time
            start_time = time.perf_counter()
            # 标志函数是否完成
            finished = threading.Event()

            def check_duration():
                while not finished.is_set():
                    elapsed_time = time.perf_counter() - start_time
                    if elapsed_time > time_limit:
                        # 如果尚未发出警告，则发出警告
                        if not getattr(func, 'warned', False):
                            logger.warning(
                                f"函数 {func.__name__} 超过了时间限制。已耗时：{elapsed_time:.4f} 秒。"
                            )
                            setattr(func, 'warned', True)
                    # 简单的延时，避免过度CPU占用
                    time.sleep(0.1)

            # 启动一个后台线程来检查运行时间
            monitor_thread = threading.Thread(target=check_duration, daemon=True)
            monitor_thread.start()

            try:
                result = func(*args, **kwargs)
            finally:
                # 标志函数已完成
                finished.set()

            elapsed_time = time.perf_counter() - start_time
            if not getattr(func, 'warned', False):
                logger.info(
                    f"函数 {func.__name__} 在 {elapsed_time:.4f} 秒内完成。"
                )
            else:
                logger.warning(
                    f"函数 {func.__name__} 已完成但有警告。总耗时：{elapsed_time:.4f} 秒。"
                )

            return result

        return wrapper

    return decorator
