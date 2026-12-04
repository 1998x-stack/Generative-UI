# V4.0.0 — evidence-first design critic

No vision model required. The default path uses real browser geometry and bounded CSS trials; no browser falls back to explicitly unverified static preflight. Human or vision agent review is optional through a digest-bound manifest. Local, approval-based design memory prioritizes tested recipes without bypassing fresh validation.

```bash
python scripts/critic.py examples/specs/interactive-math.json --out new-run --goal explore --rounds 1
python scripts/critic.py examples/specs/research-report.json --out static-run --static-only
```

See [V4 manual](references/critic-and-memory.md), [Reflexion log](evals/reflexion-v4.md), and `evals/v4/` for actual evidence. The older V1–V3 sections and tooling below remain available. No external services or API keys are needed. The default critic does not measure beauty or learning outcomes.

---

# Generative UI Skill · v3.0.0

独立的 Agent Skill：面向研究报告、教学、数学、系统架构、数据图表、商业案例与嵌入式可视化。遵循公开 Agent Skills 文件约定；不声称复制 ChatGPT 私有技术。

## v3.0.0 — Multi-candidate design competition

Five layout policies: flow, focus, rail, spread, studio; eligible policies depend on document structure. All share the same content. The competition pipeline generates real HTML, checks content fingerprints and optional browser gates, then emits a provisional goal-based preference and offline gallery. A separate explicit review tool aggregates evidence-based human/agent subjective ratings; no model service or fake aesthetic score is built in.

```bash
python scripts/compete.py examples/specs/research-report.json --out competition --browser --goal compare
python scripts/select-design.py competition/report.json --template --out competition/review.json
# Fill the review with actual visual observations before running:
python scripts/select-design.py competition/report.json --review competition/review.json --out competition/selection.json
python scripts/render.py examples/specs/interactive-math.json --variant studio -o lab.html
```

Open `evals/v3/index.html` for the five benchmark galleries. See `evals/v3-summary.json`, `evals/reflexion-v3.md`, and `references/design-competition.md`. Browser verification is not a claim of universal accessibility or actual comprehension. Previous V2 test reports are historical; the V3 report is authoritative for this version.

## v2.0.0 — Art Direction + Communication + Reflexion
- 三种构图 profile，标题/结论/局部阅读提示；对称比较、中文排版与视觉节奏优化。
- 真实数值横轴、稀疏图表直接标注、显式重点；数学实根标记、迁移问题及原生解析折叠。
- 新增设计预检、传播评估规范、反思日志及前后截图。旧 schema v1 仍兼容。
- 30/30 单元测试，30/30 Chromium 场景；无真实用户传播效果试验，无自动审美评分。

## 快速使用

```bash
python -m pip install -r requirements.txt
python scripts/validate.py examples/specs/research-report.json
python scripts/design-review.py examples/specs/research-report.json
python scripts/render.py examples/specs/research-report.json -o report.html
python scripts/evaluate.py
# 可选浏览器评测
python -m pip install -r requirements-browser.txt
python -m playwright install chromium
python scripts/evaluate.py --browser
python scripts/visual-review.py report.html --out review
```

系统 Chromium 可通过 `CHROMIUM_PATH=/path/to/chromium` 指定，脚本也会自动寻找常见可执行文件。无需 npm、API key、模型服务或网络即可打开生成的 HTML。安装依赖可能需要网络。所有脚本可从任意工作目录调用，输入路径相对于调用目录。

直接打开 `examples/index.html` 浏览 5 个成品。每个可视化都有 JSON 源文件（`examples/specs/`）。`scripts/render.py` 输出单文件 HTML；可将其作为普通静态网页部署，也可使用 iframe 嵌入。静态 chart/diagram 支持 `python scripts/export-svg.py examples/specs/neural-network.json --section 0 -o network.svg`；自定义几何及其他 SVG 使用 SKILL.md 的自定义路径。

## 安装为 Skill

解压后保留 `generative-ui-skill/` 目录名，将整个目录复制到 Agent 支持的技能发现目录。例如项目内 `.pi/skills/generative-ui-skill/`、`.agents/skills/generative-ui-skill/` 或 `.claude/skills/generative-ui-skill/`（以宿主实际版本和配置为准）。无需安装为浏览器插件。宿主兼容性未逐个实测。

示例提示词：
- 使用 generative-ui-skill，生成一个交互式二次函数 HTML，支持参数调节和重置，注明数学关系。
- 把调研材料整理成嵌入式可视化报告，包含数据来源、对比图和不确定性，不添加虚构数据。
- 画一个 Agent Harness 架构，展示有向数据流和反馈路径，要求独立 SVG。

## Architecture

`Agent → design brief → strict JSON schema → Python components → standalone HTML/CSS/SVG/JS → browser review → refinement`

- `SKILL.md`: agent workflow and progressive reference routing
- `references/`: design, charts, math, evidence, security, QA
- `tokens/`: independent light/dark palettes and shared styles
- `schemas/`: versioned JSON Schema (closed component types)
- `components/`: native renderer implementations, no arbitrary HTML in specs
- `assets/`: local JS and custom HTML template
- `scripts/`: renderer, static SVG exporter, validator, browser review, evaluation harness
- `examples/`: five self-contained artifacts and their editable specifications
- `evals/`: fixtures, rubric, actual test report and screenshots (if executed)
- `tests/`: regression tests

## Scope and limitations

The registry is intentionally finite: new components require schema + renderer + tests. Charts are intended for small datasets and use native SVG; long labels should use tables or split views. No graph auto-routing, pan/zoom, LaTeX engine, arbitrary embedded code, external API, real-time data, React dependency or ChatGPT-native widget transport. The browser review checks a defined subset of layout, contrast tokens, offline and interaction issues; it is not an exhaustive WCAG or security audit. The skill instructs the calling agent to perform subjective screenshot review separately.

## Public references

- Agent Skills specification: https://agentskills.io/specification
- OpenAI frontend guidance: https://developers.openai.com/api/docs/guides/frontend-prompt
- OpenAI UI guidelines: https://developers.openai.com/plugins/concepts/ui-guidelines
- OpenAI Apps SDK UI (optional external alternative, not bundled): https://github.com/openai/apps-sdk-ui
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- SVG: https://www.w3.org/TR/SVG2/
- JSON Schema: https://json-schema.org/draft/2020-12
