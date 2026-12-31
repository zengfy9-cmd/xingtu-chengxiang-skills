---
name: xingtu
description: 星图 Skill（工业杂志风 2D 知识地图与四层可勾选学习文档引擎）。将任意主题、零碎关键词、文章或资料转化为四层结构化学习地图（全局阶段路线图、可勾选核心知识清单、知识点关联机制、最省力行动路径），并编译为零依赖、双击秒开的单文件交互式文档 HTML（支持一键复制完整 Markdown 与进度勾选）。基于 KnowifyLab/Understand-Anything 开源二创。当用户说「星图」「知识地图」「搭全局框架」「理清脉络」「怎么入门学 XX」时触发。
license: MIT
compatibility: Requires Python 3.8+ to run scripts/build_xingtu.py; generated HTML is 100% offline with zero CDN dependencies.
metadata:
  upstream:
    - KnowifyLab/Understand-Anything (MIT)
  version: "2.0.0"
---

# 星图 Skill（Xingtu · 2D 全局知识地图与四层文档引擎 V2.0）

> **核心理念（继承自 Understand-Anything）**：*Graphs that teach > graphs that impress.*  
> 彻底抛弃花哨难读的 3D 太空球，回归「**3 秒扫完全局、一眼看清先后顺序、能勾选照着学、能一键复制 Markdown**」的实用文档地图体验；视觉上与成象 Skill 统一采用「黑 · 白 · 唯一工业红 `#E1251B`」工业杂志风。

---

## 四层信息结构（必须全部输出）

无论用户丢来几个零碎词（如「水电改造、全包半包」），还是一堆长文/资料，星图 Skill 都必须补全并输出以下**四层信息结构**：

1. **第一层 · 全局阶段路线图（2D 横向脉络）**  
   按阶段（Phase 1 → Phase 4）横向排开，一眼看清整个领域分几步、每步包含哪些核心模块、用户原本提到的词落在全局哪里。
2. **第二层 · 可勾选核心知识清单（文档列表）**  
   拆解出 `8–16` 个真正决定成败的关键节点（宁缺毋滥，拒绝注水），每条自带：
   - 勾选框（自动本地保存学习进度）
   - 一句话人话定义
   - **🚨 新手必避坑**（`pitfall`）
   - **⚡ 最小行动**（`action`）
   - **「交给成象 3D 拆解 →」** 一键复制联动指令
3. **第三层 · 知识点关联机制（Topology & Edges）**  
   明确标出节点之间的真实因果与依赖关系（支持按类型筛选）：
   - `prerequisite`（前置依赖：先搞懂 A 才能做 B）
   - `builds_on`（进阶延伸：B 在 A 基础上展开）
   - `pitfall_link`（避坑关联：A 没做好会直接导致 B 翻车/多花钱）
   - `contrast`（易混对比：A 和 B 经常被搞混，需要并排区分）
4. **第四层 · 最省力的切入点与行动路径（Entry Point & Action Path）**  
   基于 `references/tour-topology.md` 的拓扑评分（Fan-In 枢纽度 + 零门槛度），直接给出：
   - **第一脚从哪踩最省力 / 最省钱**（唯一红框推荐切入点 + 理由）
   - **3–4 阶段行动顺序**（每一步只做最关键的 1 个动作，快速拿正反馈）

---

## 标准执行流程（4 步）

### Step 1：收集用户输入与补全盲区
- 若用户只给了 2–5 个零碎词（例如「想懂装修，只知道水电改造、全包半包」），先保留用户提到的词作为**锚点节点**（标注 `from_user: true`），再自动补全上下游完整脉络。
- 若用户给了文件/链接/笔记目录，先读完提炼核心概念，再做去重合并。

### Step 2：编写符合规范的星图 JSON
阅读 `references/graph-schema.md`，把结构写入 `<topic>-xingtu.json`（默认放在当前项目输出目录或 D 盘工作目录，**不往 C 盘乱写**）。

质量红线（写 JSON 时自查）：
- 节点数控制在 **10–16 个**（少于 8 个太单薄，超过 18 个文档过长）。
- 必须有且仅有 **1 个** `level: 0` 的主题母节点。
- 每个节点必须包含 `pitfall`（新手最容易踩的 1 个具体坑）和 `action`（当下就能做的 1 个最小动作）。
- 边数量控制在节点数的 `1.2x–1.8x`，每条边都必须有中文 `label`（写清为什么连，如「决定预算上限」「隐蔽工程不可逆」）。

### Step 3：运行确定性脚本编译单文件交互文档 HTML
不要手写冗长 HTML！直接调用内置脚本：

```bash
python <skill-dir>/scripts/build_xingtu.py <topic>-xingtu.json -o <topic>-xingtu.html
```

脚本会自动完成：
1. 校验所有节点 ID、边引用、母节点唯一性与无孤立点；
2. 计算每个节点的 **Fan-In（被依赖次数）**、**Fan-Out（影响范围）** 与 **最省力切入点推荐分**；
3. 注入 `templates/xingtu-3d-viewer.html`，生成**零外网依赖、双击秒开**的工业杂志风 2D 路线图 + 四层可勾选文档 HTML。

### Step 4：交付与双 Skill 联动
向用户回报：
1. 生成的 HTML 路径与精简文字版（切入点 + 行动顺序 + 必避 3 坑）；
2. 提示用户：页面右上角可**一键复制完整 Markdown** 粘贴进飞书/Notion；看到任何抽象难懂的物理/系统概念，点卡片上的 **「交给成象 3D 拆解 →」** 即可一键调用 **成象 Skill（`chengxiang`）** 生成动态 3D 原理模型。

---

## 参考文档
- `references/graph-schema.md`：星图 JSON 完整字段规范
- `references/tour-topology.md`：切入点评分与行动路径算法说明
