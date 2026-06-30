# MyNeuro

AI VTuber / Live Streaming Robot，基于事件驱动架构。

## 项目结构

```
MyNeuro/
  src/myneuro/
    main.py             # 入口
    bot.py              # 主机器人逻辑
    config.py           # 配置定义
    webui.py            # Gradio 配置界面
    data/               # 数据模型（原 zerolan-data）
      pipeline/         # Pipeline 数据模型
      protocol/         # 通信协议
      danmaku.py        # 弹幕数据
      prompt.py         # TTS 提示
      state.py          # 服务状态
    pipeline/           # Pipeline 实现（ASR、LLM、TTS 等）
    services/           # 外部服务（直播、OBS、Live2D、浏览器等）
    agent/              # AI Agent 框架
    character/          # 角色配置
    common/             # 公共工具
    devices/            # 设备接口
    event/              # 事件系统
    framework/          # 框架基类
    manager/            # 配置/提示管理器
  tests/
  resources/
```

## 安装

```bash
uv sync
```

## 运行

```bash
uv run myneuro
```
