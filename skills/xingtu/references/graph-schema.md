# 星图 JSON Schema（二创自 KnowifyLab/Understand-Anything）

基于 `Understand-Anything` 的 `nodes / edges / layers` 图谱契约，针对泛知识学习与 3D 渲染扩展了「三层信息结构」字段。

## 顶层结构

```json
{
  "title": "新房装修全流程",
  "subtitle": "从「水电改造、全包半包」零碎词展开的防坑全局星图",
  "domain": "生活实战 · 房产装修",
  "user_seeds": ["水电改造", "全包半包"],
  "entry_recommendation": {
    "node_id": "n_measure",
    "headline": "最省力切入点：先量房算清总预算，再谈全包还是半包",
    "reason": "90% 装修超支不是买贵了，而是没拿精确尺寸和预算表就被销售带着走。"
  },
  "phases": [
    { "id": 1, "name": "阶段 1 · 定盘子（量房/预算/方式）", "goal": "算清账、防被坑" },
    { "id": 2, "name": "阶段 2 · 隐蔽工程（拆改/水电/防水）", "goal": "埋在墙里的绝不能返工" },
    { "id": 3, "name": "阶段 3 · 面子工程（泥瓦/木工/油漆）", "goal": "决定颜值与耐用度" },
    { "id": 4, "name": "阶段 4 · 安装入住（主材/软装/验收）", "goal": "环保达标稳稳入住" }
  ],
  "nodes": [ ... ],
  "edges": [ ... ]
}
```

## Node 节点字段

| 字段 | 类型 | 必填 | 说明 |
| :--- | :--- | :---: | :--- |
| `id` | string | ✅ | 唯一标识，如 `n_root`、`n_water_elec` |
| `name` | string | ✅ | 节点简称（≤ 8 字，保证 3D 标牌锐利不挤） |
| `level` | int (0/1/2) | ✅ | `0`=中心母星（仅 1 个），`1`=核心主星（3–5 个），`2`=实战卫星（6–12 个） |
| `phase` | int (1..4) | ✅ | 所属行动阶段 ID，用于 3D 阶梯金字塔分层与行动清单 |
| `from_user` | boolean | 可选 | `true` 表示来自用户原始零碎词，3D 视图中会高亮标出「你原本知道的词」 |
| `summary` | string | ✅ | 一句话人话定义（≤ 45 字） |
| `why` | string | ✅ | 为什么重要 / 不懂会怎样 |
| `pitfall` | string | ✅ | 1 个最真实的踩坑警报 |
| `action` | string | ✅ | 立刻就能执行的最小动作（拿正反馈） |
| `chengxiang_prompt` | string | 可选 | 一键联动「成象 Skill」的专属 3D 拆解提示词 |

## Edge 关联边字段

| 字段 | 类型 | 必填 | 说明 |
| :--- | :--- | :---: | :--- |
| `source` | string | ✅ | 起点节点 ID |
| `target` | string | ✅ | 终点节点 ID |
| `type` | enum | ✅ | `prerequisite`（前置依赖） \| `builds_on`（进阶延伸） \| `pitfall_link`（避坑联动） \| `contrast`（易混对比） |
| `label` | string | ✅ | 简短动词关系说明（≤ 12 字），如「决定点位布局」「漏做会渗水返工」 |
| `weight` | float | 可选 | `0.5–1.0`，默认 `0.8` |
