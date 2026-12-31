# Third-Party Notices & Upstream Attribution

本项目 **星图 × 成象（xingtu-chengxiang-skills）** 是基于以下 GitHub 高星开源项目（均为 MIT License）的二次创作与融合升级。我们严格保留上游版权声明，并在此致谢原项目作者与社区贡献者。

---

## 1. KnowifyLab/Understand-Anything (MIT License)
- **Repository**: https://github.com/KnowifyLab/Understand-Anything
- **Copyright**: Copyright (c) 2026 Yuxiang Lin / Copyright (c) 2026 Infinite Universe, Inc.
- **二创继承与改造点**：
  - 继承了 `article-analyzer.md` 的节点/关系图谱 JSON 结构规范与 `tour-builder.md` 的图拓扑分析思路（Fan-In 核心枢纽识别、Entry Point 最佳切入点评分、BFS 最省力学习路径）。
  - 改造为面向**泛知识与生活/实战领域**（不局限于代码库）的 **星图 Skill（`skills/xingtu`）**，封装三层信息结构（核心知识清单 / 知识点关联性 / 最省力切入点与行动路径），并以零服务单文件 3D 星系 HTML 交付。

## 2. nicobailon/visual-explainer (MIT License)
- **Repository**: https://github.com/nicobailon/visual-explainer
- **Copyright**: Copyright (c) 2025 Nico Bailon
- **二创继承与改造点**：
  - 继承了 `SKILL.md` 的「Show, don't tell」反 AI 廉价味（Anti-Slop）视觉铁律（首屏即答案、画机制不画空框、拒绝廉价渐变与无意义装饰）及 `.claude-plugin` 多端插件分发规范。
  - 改造为中文优先、3D 立体交互为主引擎的 **成象 Skill（`skills/chengxiang`）**。

## 3. CloudAI-X/threejs-skills (MIT License)
- **Repository**: https://github.com/CloudAI-X/threejs-skills
- **Copyright**: Copyright (c) 2026 CloudAI-X
- **二创继承与改造点**：
  - 继承了 `threejs-labels`、`threejs-lighting`、`threejs-materials`、`threejs-interaction` 中的 Three.js 最佳实践（PBR 物理材质、平滑相机交互、清晰投影 HTML 标牌与遮挡处理）。
  - 封装为 `skills/chengxiang/references/threejs-3d-craft.md` 与 `templates/chengxiang-3d-shell.html`，内置 3D 爆炸分层拆解、物理联动状态演示、黑曜/白瓷双材质与一键导出高清 PNG 能力。

## 4. Runtime Open-Source Libraries (MIT License)
- **Three.js** (`mrdoob/three.js`, MIT License) — WebGL 3D 渲染引擎，通过 CDN 加载于生成的单文件 HTML 产物中。
- **3d-force-graph** (`vasturiano/3d-force-graph`, MIT License) — 3D 知识图谱与星系布局设计灵感来源。
