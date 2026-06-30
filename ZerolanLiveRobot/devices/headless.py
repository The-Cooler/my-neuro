import platform
import os
import subprocess

from loguru import logger


def is_headless():
    system = platform.system()

    # Linux/macOS
    if system in ["Linux", "Darwin"]:
        # 1. Check display server
        if not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")):
            logger.info("无头检测：DISPLAY 和 WAYLAND_DISPLAY 均未设置。")
            return True

        # 2. Check session type
        if os.environ.get("XDG_SESSION_TYPE") == "tty":
            logger.info("无头检测：检测到 XDG_SESSION_TYPE='tty'。")
            return True

        # 3. Check SSH
        if os.environ.get("SSH_CLIENT") and not os.environ.get("DISPLAY"):
            logger.info("无头检测：存在 SSH_CLIENT 但缺少 DISPLAY")
            return True

        # 4. Check by command
        try:
            result = subprocess.run(
                ["xset", "q"],  # Run X11 command, returns != 0 if headless
                capture_output=True,
                timeout=1
            )
            if result.returncode != 0:
                logger.info(f"无头检测：'xset q' 失败 (rc={result.returncode})。")
                return True
        except FileNotFoundError:
            logger.info("无头检测：未找到 'xset'——假定没有 X11。")
            return True
        except subprocess.TimeoutExpired:
            logger.info("无头检测：'xset q' 超时——假定没有 X11。")
            return True

    # Windows
    elif system == "Windows":
        # Server Core or SSH session?
        import ctypes
        width = ctypes.windll.user32.GetSystemMetrics(0)  # SM_CXSCREEN
        if width == 0:
            logger.info("无头检测：GetSystemMetrics(0) == 0（无屏幕）。")
            return True

    return False
