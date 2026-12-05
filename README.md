# 青禾轻食 FreshBowl · AI 经营助手（v0.4）

零外部依赖（纯 Python 3.9 标准库后端 + 原生 HTML/CSS/JS macOS 桌面工作台），支持**每位访客独立会话隔离**，既可本地运行，也可零改造一键部署至 **Vercel**。

- **三态自适应工作台 + 教学联动**：极简首页起步 → 动态证据画布飞入 + 左侧导航 `AI关联` 高亮 + 一键直跳完整后台页；
- **5 核心节点 3 循环流水线**：意图校验 → 主动澄清（≤2轮） → 分层工具调用与容错 → 规则算账与线索分叉 → 审批草稿 + Todo 基线追踪；
- **开盒品控与供应商溯源**：登记开盒时间、效期与进货供应商，差评直溯具体批次与供货源头；
- **双推理引擎**：内置本地动态推理（改数即重判），并支持通过服务端环境变量 `DEEPSEEK_API_KEY`（安全托管、绝不暴露至 GitHub 或前端）接入 **DeepSeek API**。

## 本地运行

```bash
python3 server.py
```

启动后访问 `http://127.0.0.1:8765`。

## Vercel 在线部署

仓库已内置 `vercel.json`、`api/index.py`、`public/` 与 `.gitignore`。推送至 GitHub 后在 Vercel 导入项目即可直接部署；如需启用真大模型，请在 Vercel `Settings -> Environment Variables` 安全配置 `DEEPSEEK_API_KEY`。
