# 星图 × 成象（Xingtu × Chengxiang Skills V2.0）

> **仰观星图，俯察成象。**  
> 一套面向 AI Agent（Claude Code / Codex / Cursor / Antigravity / Gemini CLI）的 **开源学习地图 × 3D 动态原理可视化双 Skill 套件**。

- **星图 Skill（`xingtu` V2.0）**：把零碎关键词和散乱资料，自动搭出**四层学习地图**（① 2D 全局阶段路线图 ② 可勾选核心知识清单 ③ 知识点关联机制 ④ 最省力切入点与行动路径），编译为**零外网依赖、白纸黑字高对比、双击秒开、支持一键复制 Markdown** 的单文件 HTML。
- **成象 Skill（`chengxiang` V2.0）**：把看文字死活看不懂的复杂原理，直接变成**工业杂志风（黑·白·亮银·唯一工业红 `#E1251B`）可 360° 旋转、可爆炸拆解、自带真实因果联动动画与手动力度滑块**的 3D 立体模型，零生图 API 费、文字 100% 锐利。

---

## 一行命令安装（支持 Claude Code / Codex / Cursor / Antigravity）

```bash
npx skills add zengfy9-cmd/xingtu-chengxiang-skills
```

### 或手动安装
将本仓库的 `skills/xingtu` 与 `skills/chengxiang` 复制到你的 Agent Skills 目录：
- Claude Code：`~/.claude/skills/`
- Codex / Antigravity / Cursor：`.agents/skills/` 或你的自定义 Skills 目录

---

## 内置可交互 Demo（双击浏览器直接打开，100% 离线可用）

1. **星图 Skill Demo**：[`demos/xingtu-renovation-3d.html`](demos/xingtu-renovation-3d.html)  
   *《新房装修全流程 · 全局知识地图》*——仅从「水电改造、全包半包」几个零碎词出发，自动拆出 14 个核心节点、4 阶段横向路线图、可勾选并本地保存进度的文档清单、21 条关联机制与一键复制 Markdown。
2. **成象 Skill Demo**：[`demos/chengxiang-car-brake-3d.html`](demos/chengxiang-car-brake-3d.html)  
   *《汽车刹车 / 手机镜头防抖 / AI Agent · 工业杂志 3D 动态因果演示》*——打开即播「脚踩踏板 → 液压油冲入 → 3 颗活塞顶出夹死刹车片 → 刹车盘急停发热」完整因果链，支持拖动「🦶 脚踩刹车力度」滑块、切换 **💥 爆炸拆解**，底部 4 步因果条实时亮灯。

---

## 对话触发示例

- **调用星图 Skill**：
  > 用星图 Skill 帮我拆解「新房装修全流程」，我现在只知道水电改造、全包半包这几个词，帮我生成四层知识地图和可勾选学习清单。
- **调用成象 Skill**：
  > 用成象 Skill 帮我做一个「汽车液压盘式刹车怎么让几吨重的车稳稳停住」的 3D 立体动态因果模型，要能踩踏板看联动、能一键爆炸拆开看。

### 双 Skill 联动闭环
先用 **星图 Skill** 3 秒扫清全局、勾选照着学 → 遇到哪个抽象硬核概念看不懂，直接点卡片上的 **「交给成象 3D 拆解 →」** 复制联动指令，一键调用 **成象 Skill** 把它变成看得见、摸得着的动态 3D 模型。

---

## 基于高星开源项目二创（全部 MIT 协议）

详见 [NOTICE.md](NOTICE.md)：
- **星图 Skill (`skills/xingtu`)**：二创自 [`KnowifyLab/Understand-Anything`](https://github.com/KnowifyLab/Understand-Anything)（MIT）
- **成象 Skill (`skills/chengxiang`)**：二创自 [`nicobailon/visual-explainer`](https://github.com/nicobailon/visual-explainer)（MIT）、[`CloudAI-X/threejs-skills`](https://github.com/CloudAI-X/threejs-skills)（MIT）与 [`mrdoob/three.js`](https://github.com/mrdoob/three.js)（MIT）

---

## License

MIT © 2026. Upstream licenses preserved in [NOTICE.md](NOTICE.md).
