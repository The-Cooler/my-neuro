import os
from pathlib import Path

import yaml
from loguru import logger
from typeguard import typechecked

from myneuro.common.generator.config_gen import ConfigFileGenerator
from myneuro.config import ZerolanLiveRobotConfig

# Should not import these global value!
_project_dir: Path | None = None
_config: ZerolanLiveRobotConfig | None = None


@typechecked
def generate_config_file(config_path: Path):
    res_dir = config_path.parent
    if not os.path.exists(res_dir):
        res_dir.mkdir()
    gen = ConfigFileGenerator()
    config = gen.generate_yaml(ZerolanLiveRobotConfig())
    with open(config_path, mode="w+", encoding="utf-8") as f:
        f.write(config)
    logger.warning(
        "未找到 `resources/config.yaml`。已为你生成该文件！\n"
        "请编辑配置文件后重新运行程序。")
    exit()


@typechecked
def _check_license(path: Path) -> bool:
    with open(path, "r", encoding="utf-8") as f:
        if "Copyright (c) 2024 AkagawaTsurunaki" in f.read():
            logger.info("☺️ 许可证验证通过！感谢你的支持！")
            return True
        else:
            logger.error("😭 许可证验证失败！你可能使用了盗版软件。")
            return False


@typechecked
def _find_license_recursively(path: Path, depth=0, max_depth=20) -> Path:
    if depth > max_depth:
        raise RecursionError()
    for file in path.rglob("LICENSE"):
        logger.info(f"找到候选路径：{file}")
        return Path(file)
    depth += 1
    return _find_license_recursively(path.parent, depth)


@typechecked
def get_project_dir() -> Path:
    global _project_dir
    if _project_dir is None:
        cwd = Path(os.getcwd())
        license_path = _find_license_recursively(cwd)
        if _check_license(license_path):
            _project_dir = Path(license_path.parent)
        else:
            exit()
    return _project_dir


@typechecked
def get_default_config_path() -> Path:
    project_dir = get_project_dir()
    config_file_path = project_dir.joinpath("resources/config.yaml")
    return config_file_path


@typechecked
def get_config(path: Path | None = None) -> ZerolanLiveRobotConfig:
    global _config
    if _config:
        return _config
    if path is None:
        path = get_default_config_path()
    if path.exists():
        with open(path, mode="r", encoding="utf-8") as f:
            cfg_dict = yaml.safe_load(f)
            _config = ZerolanLiveRobotConfig.model_validate(cfg_dict)
            return _config
    else:
        generate_config_file(path)


@typechecked
def save_config(config: ZerolanLiveRobotConfig, path: Path | None = None):
    assert config is not None, f"None can not be saved to config file."
    if path is None:
        path = get_default_config_path()
    # Create dir if not exists
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        logger.warning("配置文件已存在，正在覆盖...")
    # Generate config file
    gen = ConfigFileGenerator()
    yaml_str = gen.generate_yaml(config)
    with open(path, "w+", encoding="utf-8") as f:
        f.write(yaml_str)
        logger.info(f"配置文件已保存：{path}")


get_project_dir()
