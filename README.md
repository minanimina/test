# Tiny GitHub Connector Demo

A deliberately small Python repo for testing GitHub/Codex queries with minimal token cost.

## What to ask after connecting GitHub

```text
@GitHub 用5句话概括这个repo做什么。
@GitHub 列出这个repo最重要的5个文件，并各用一句话说明作用。
@GitHub 这个repo的入口文件在哪里？只回答文件路径和理由。
@GitHub 找到登录逻辑在哪里实现。只列文件路径。
@GitHub 找到数据库连接初始化代码。只给文件路径和函数名。
@GitHub 这个项目的配置从哪里读取？简短回答。
@GitHub review this repo，只找bug，不要风格建议。
@GitHub 为这个repo生成测试清单，最多5条。
```

## Run locally

```bash
python -m pytest
python src/app.py
```
