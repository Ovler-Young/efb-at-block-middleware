# AtBlockMiddleware: EFB 中间件

**Middleware ID**: `at_block.AtBlockMiddleware`

用于屏蔽 QQ Q群管家 (QQ UID 2854196310) 发送的 @all 提醒效果，防止在 Telegram 侧触发不必要的 mention 通知。

## 依赖

* Python >=3.10
* EFB >=2.0.0

## 安装

```bash
pip3 install git+https://github.com/Ovler-Young/efb-at-block-middleware.git
```

## 配置

在 `~/.ehforwarderbot/profiles/default/config.yaml` 中添加中间件：

```yaml
middlewares:
- at_block.AtBlockMiddleware
```

重启 EFB 即可。

## 原理

当 Q群管家 (2854196310) 发送含 @all 的消息时，中间件会清除消息的 `substitutions` 属性。消息文本中的 @all 仍然可见，但不再触发 Telegram 的 mention 通知。

## 开发

```bash
uv sync
uv run pyrefly check
```
