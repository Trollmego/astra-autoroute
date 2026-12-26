# Astra AutoRoute · 快速入门

AutoRoute 会先用英语复述你的需求并显示选定的推理级别。简单任务直接在主对话中完成。处理较难的任务时，如果条件允许，会请求一个子代理。

将以下命令发送给 Codex，然后开启新对话。

```text
$skill-installer install https://github.com/Trollmego/astra-autoroute/tree/main/skills/astra-autoroute
```

> $astra-autoroute 添加 CSV 导出功能，保留列名和列顺序。

如需自动启用，请将下方链接中的指令添加到 AGENTS.md。Economy 优先节省用量，Balanced 是默认模式，Quality 在错误难以发现时增加检查。

主对话的设置不会改变。委派任务可能增加令牌用量。请将报告和会话日志保留在本地。

[Automatic mode](../README.md#automatic-mode) · [Dashboard](../skills/astra-autoroute/references/dashboard.md) · [English](../README.md)
