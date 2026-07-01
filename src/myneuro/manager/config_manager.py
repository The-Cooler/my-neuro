import os
from pathlib import Path

import yaml
from loguru import logger
from typeguard import typechecked

from myneuro.common.generator.config_gen import ConfigFileGenerator
from myneuro.config import MyNeuroConfig

# Should not import these global value!
_project_dir: Path | None = None
_config: MyNeuroConfig | None = None


@typechecked
def generate_config_file(config_path: Path):
    res_dir = config_path.parent
    if not os.path.exists(res_dir):
        res_dir.mkdir()
    gen = ConfigFileGenerator()
    config = gen.generate_yaml(MyNeuroConfig())
    with open(config_path, mode="w+", encoding="utf-8") as f:
        f.write(config)
    logger.warning(
        "未找到 `resources/config.yaml`。已为你生成该文件！\n"
        "请编辑配置文件后重新运行程序。")
    exit()


@typechecked
def get_project_dir() -> Path:
    global _project_dir
    if _project_dir is None:
        _project_dir = Path(os.getcwd())
    return _project_dir


@typechecked
def get_default_config_path() -> Path:
    project_dir = get_project_dir()
    config_file_path = project_dir.joinpath("resources/config.yaml")
    return config_file_path


@typechecked
def get_config(path: Path | None = None) -> MyNeuroConfig:
    global _config
    if _config:
        return _config
    if path is None:
        path = get_default_config_path()
    if path.exists():
        with open(path, mode="r+", encoding="utf-8") as f:
            cfg_dict = yaml.safe_load(f)
            _config = MyNeuroConfig.model_validate(cfg_dict)
            return _config
    else:
        generate_config_file(path)


@typechecked
def save_config(config: MyNeuroConfig, path: Path | None = None):
    assert config is not None, "None 无法保存到配置文件。"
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
