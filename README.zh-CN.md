# Generative UI · 中文指南

[English](README.md)

面向 AI Agent 的证据优先设计引擎：以结构化 JSON 生成独立 HTML/SVG，通过多种构图探索、浏览器几何检测、受约束修复、回归验证和设计经验库持续改进。默认无需多模态模型。

## 快速使用

```bash
git clone https://github.com/1998x-stack/Generative-UI.git generative-ui-skill
cd generative-ui-skill
python -m pip install -r requirements.txt
python scripts/render.py examples/specs/research-report.json -o report.html
```

使用普通浏览器打开 `report.html`。浏览器质量检查可安装 `requirements-browser.txt` 和 Playwright Chromium；没有浏览器时，可执行 `python scripts/critic.py examples/specs/research-report.json --out static-run --static-only`，但结果不代表视觉质量经过验证。

## 设计理念

从视觉层级到传播目的，从单一设计到候选竞优，从反思修复到证据化经验积累。五种构图：Flow、Focus、Rail、Spread、Studio。设计经验只能经过显式审批后复用，且需要重新验证。多模态评审是可选增强能力，不是运行依赖。

查看 [技能文档](SKILL.md)、[原版完整指南](docs/ORIGINAL-README.md)、[案例](examples/index.html)、[V4 评测](evals/v4/summary.json) 和 [反思记录](evals/reflexion-v4.md)。历史评测不能证明真实读者理解或艺术质量的改善。当前没有指定开源许可证，且本项目并非 OpenAI 官方产品。
