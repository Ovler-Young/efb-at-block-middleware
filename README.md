# AtBlockMiddleware: A middleware for EFB

## Notice

**Middleware ID**: `at_block.AtBlockMiddleware`

**AtBlockMiddleware** is a middleware for EFB, to strip @all mentions from QQ Group Manager (Q群管家, QQ UID 2854196310), preventing unwanted mention notifications on Telegram side.

You need to use **AtBlockMiddleware** on top of [EFB](https://ehforwarderbot.readthedocs.io). Please check the document and install EFB first.

## Dependencies

* Python >=3.10
* EFB >=2.0.0

## Install

* Install

```bash
pip3 install git+https://github.com/Ovler-Young/efb-at-block-middleware.git
```

* Register to EFB
Following [this document](https://ehforwarderbot.readthedocs.io/en/latest/getting-started.html) to edit the config file. The config file by default is `~/.ehforwarderbot/profiles/default`. It should look like:

```yaml
master_channel: foo.demo_master
slave_channels:
- foo.demo_slave
- bar.dummy
middlewares:
- foo.other_middlewares
- at_block.AtBlockMiddleware
```

You only need to add the last line to your config file.

* Restart EFB.

## How it works

When QQ Group Manager (2854196310) sends a message with @all, the middleware removes the `substitutions` from the message, so the @all text remains visible but no longer triggers a Telegram mention notification.

## Development

```bash
uv sync
uv run pyrefly check
```
