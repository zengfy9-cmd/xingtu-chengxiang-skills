#!/usr/bin/env python3
"""
星图 Skill 确定性构建脚本 (build_xingtu.py)
二创自 KnowifyLab/Understand-Anything 的 tour-builder 拓扑分析思路：
1. 校验星图 JSON 三层结构完整性
2. 计算 Fan-In / Fan-Out、自动推荐最省力切入点与行动路径
3. 计算无重叠 3D 宇宙星系坐标与 3D 阶梯分层坐标
4. 注入 templates/xingtu-3d-viewer.html 输出单文件交互式 3D HTML
"""

import argparse
import json
import math
import sys
from collections import defaultdict, deque
from pathlib import Path


def validate_and_enrich(data: dict) -> dict:
    nodes = data.get("nodes", [])
    edges = data.get("edges", [])
    phases = data.get("phases", [])

    if not nodes:
        raise ValueError("nodes 不能为空")

    node_map = {}
    roots = []
    for n in nodes:
        for req in ("id", "name", "level", "phase", "summary"):
            if req not in n:
                raise ValueError(f"节点缺少必填字段 {req}: {n}")
        if n["id"] in node_map:
            raise ValueError(f"重复节点 ID: {n['id']}")
        node_map[n["id"]] = n
        if n["level"] == 0:
            roots.append(n["id"])

    if len(roots) != 1:
        raise ValueError(f"必须有且仅有 1 个 level=0 的中心母星，当前发现 {len(roots)} 个")
    root_id = roots[0]

    # 边校验与拓扑统计
    fan_in = defaultdict(int)
    fan_out = defaultdict(int)
    prereq_in = defaultdict(int)
    adj_undirected = defaultdict(set)
    adj_out = defaultdict(list)

    valid_types = {"prerequisite", "builds_on", "pitfall_link", "contrast"}
    for e in edges:
        s, t = e.get("source"), e.get("target")
        if s not in node_map or t not in node_map:
            raise ValueError(f"边引用了不存在的节点: {s} -> {t}")
        etype = e.get("type", "builds_on")
        if etype not in valid_types:
            e["type"] = "builds_on"
        fan_out[s] += 1
        fan_in[t] += 1
        if e["type"] == "prerequisite":
            prereq_in[t] += 1
        adj_undirected[s].add(t)
        adj_undirected[t].add(s)
        adj_out[s].append(t)

    # 检查连通性（提醒孤立点）
    visited = set()
    q = deque([root_id])
    while q:
        cur = q.popleft()
        if cur in visited:
            continue
        visited.add(cur)
        for nxt in adj_undirected[cur]:
            if nxt not in visited:
                q.append(nxt)
    orphans = [nid for nid in node_map if nid not in visited]
    if orphans:
        print(f"[warn] 发现 {len(orphans)} 个未连到主星系的孤立节点，自动补充归属连线: {orphans}", file=sys.stderr)
        for oid in orphans:
            edges.append({
                "source": root_id,
                "target": oid,
                "type": "builds_on",
                "label": "核心组成部分",
                "weight": 0.6,
            })
            fan_out[root_id] += 1
            fan_in[oid] += 1

    # 自动计算最省力切入点（若未手动指定）
    if not data.get("entry_recommendation"):
        best_id, best_score = None, -1
        for n in nodes:
            if n["level"] == 0:
                continue
            score = 0
            if n["phase"] == 1:
                score += 4
            if prereq_in[n["id"]] == 0:
                score += 3
            if fan_out[n["id"]] >= 2:
                score += 2
            if n.get("from_user"):
                score += 1
            if score > best_score:
                best_score = score
                best_id = n["id"]
        best_node = node_map[best_id or root_id]
        data["entry_recommendation"] = {
            "node_id": best_node["id"],
            "headline": f"最省力切入点：先搞定「{best_node['name']}」",
            "reason": best_node.get("why") or best_node["summary"],
        }

    # 为节点写入拓扑指标与默认成象联动提示词
    for n in nodes:
        nid = n["id"]
        n["fan_in"] = fan_in[nid]
        n["fan_out"] = fan_out[nid]
        n["leverage"] = fan_out[nid] + fan_in[nid]
        n.setdefault("pitfall", "容易只看表面概念，忽略前后环节的衔接顺序。")
        n.setdefault("action", f"用 5 分钟写下你在「{n['name']}」上最关心的 1 个问题并动手验证。")
        n.setdefault("why", n["summary"])
        n.setdefault(
            "chengxiang_prompt",
            f"/chengxiang 把「{data.get('title', '')} - {n['name']}」做成可 360° 旋转和爆炸拆解的 3D 立体交互图解",
        )

    # ===== 计算确定性 3D 坐标：阵型 1（宇宙星系） & 阵型 2（3D 阶梯金字塔） =====
    l1_nodes = [n for n in nodes if n["level"] == 1]
    l2_nodes = [n for n in nodes if n["level"] >= 2]

    # 母星在原点
    node_map[root_id]["pos_galaxy"] = [0.0, 0.0, 0.0]

    # 内环主星（L1）沿倾角环分布
    l1_angles = {}
    for idx, n in enumerate(l1_nodes):
        ang = (idx / max(len(l1_nodes), 1)) * math.tau + 0.35
        l1_angles[n["id"]] = ang
        r = 3.35
        y = math.sin(ang * 2.0) * 0.95
        n["pos_galaxy"] = [round(math.cos(ang) * r, 2), round(y, 2), round(math.sin(ang) * r, 2)]

    # 外环卫星（L2）尽量靠近其连接的 L1 主星方向，避免连线乱交叉
    l1_id_set = set(l1_angles.keys())
    parent_buckets = defaultdict(list)
    for n in l2_nodes:
        nid = n["id"]
        parents = [e["source"] for e in edges if e["target"] == nid and e["source"] in l1_id_set]
        if not parents:
            parents = [e["target"] for e in edges if e["source"] == nid and e["target"] in l1_id_set]
        pid = parents[0] if parents else (l1_nodes[0]["id"] if l1_nodes else root_id)
        parent_buckets[pid].append(n)

    for pid, group in parent_buckets.items():
        base_ang = l1_angles.get(pid, 0.0)
        count = len(group)
        spread = min(1.05, 0.42 * count)
        for i, n in enumerate(group):
            offset = 0.0 if count == 1 else (i / (count - 1) - 0.5) * spread
            ang = base_ang + offset
            r = 5.8 + (i % 2) * 0.85
            y = ((i % 3) - 1) * 1.45 + math.cos(ang) * 0.65
            n["pos_galaxy"] = [round(math.cos(ang) * r, 2), round(y, 2), round(math.sin(ang) * r, 2)]

    # 阵型 2：按 phase（阶段 1→4）排布成 3D 阶梯金字塔（从上到下/由浅入深）
    phase_buckets = defaultdict(list)
    for n in nodes:
        if n["level"] == 0:
            n["pos_steps"] = [0.0, 3.1, 0.0]
        else:
            phase_buckets[n["phase"]].append(n)

    sorted_phases = sorted(phase_buckets.keys())
    for p_idx, ph in enumerate(sorted_phases):
        grp = phase_buckets[ph]
        y = round(1.5 - p_idx * 1.55, 2)
        ring_r = 2.4 + p_idx * 0.95
        for i, n in enumerate(grp):
            ang = (i / max(len(grp), 1)) * math.tau + p_idx * 0.55
            n["pos_steps"] = [round(math.cos(ang) * ring_r, 2), y, round(math.sin(ang) * ring_r, 2)]

    # 补全 phases 元数据
    if not phases:
        data["phases"] = [{"id": p, "name": f"阶段 {p}", "goal": ""} for p in sorted_phases]

    data["stats"] = {
        "node_count": len(nodes),
        "edge_count": len(edges),
        "phase_count": len(data["phases"]),
        "hub_node": max((n for n in nodes if n["level"] > 0), key=lambda x: x["leverage"], default=node_map[root_id])["name"],
    }
    return data


def build_html(data: dict, template_path: Path) -> str:
    tpl = template_path.read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    if "__XINGTU_DATA__" not in tpl:
        raise RuntimeError("模板缺少 __XINGTU_DATA__ 占位符")
    html = tpl.replace("__XINGTU_DATA__", payload)
    html = html.replace("__XINGTU_TITLE__", data.get("title", "星图 3D 知识地图"))
    return html


def main():
    parser = argparse.ArgumentParser(description="将星图 JSON 编译为单文件 3D 交互知识星图 HTML")
    parser.add_argument("input", help="输入 JSON 路径")
    parser.add_argument("-o", "--output", required=True, help="输出 HTML 路径")
    parser.add_argument("--template", help="可选：自定义模板 HTML 路径")
    args = parser.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.output)
    tpl_path = Path(args.template) if args.template else (Path(__file__).resolve().parent.parent / "templates" / "xingtu-3d-viewer.html")

    raw = json.loads(in_path.read_text(encoding="utf-8"))
    enriched = validate_and_enrich(raw)
    html = build_html(enriched, tpl_path)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    print(
        f"[OK] 已生成 3D 星图: {out_path} "
        f"(节点 {enriched['stats']['node_count']} / 关联 {enriched['stats']['edge_count']} / "
        f"核心枢纽: {enriched['stats']['hub_node']} / "
        f"推荐切入点: {enriched['entry_recommendation']['headline']})"
    )


if __name__ == "__main__":
    main()
