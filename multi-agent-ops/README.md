# Multi-Agent Operations Automation MVP

一个基于 **CrewAI** 的多智能体协同运营自动化系统，使用 4 个 AI Agent 完成「热点发现 → 策略制定 → 文案生成 → 模拟发布」全流程。

## ✨ 核心能力
- **热点研究员**：从科技/AI/职场领域发现并提炼今日热点
- **内容策略师**：将洞察转化为可执行的内容策略（角度+情绪+平台）
- **文案写手**：生成适配公众号、小红书、Twitter 的多版本文案
- **发布经理**：模拟排期并输出质量检查表

## 🧠 技术亮点
- **长链推理**：Task 顺序执行，上一步输出作为下一步上下文
- **多 Agent 协作**：四个专业化角色协同工作，替代 70% 的重复脑力劳动
- **开箱即用**：只需配置 API Key 即可运行（默认 GPT-3.5 Turbo）

## 📦 快速开始
1. 克隆仓库  
   ```bash
   git clone https://github.com/yourname/multi-agent-ops.git
   cd multi-agent-ops