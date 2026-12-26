#!/usr/bin/env python3
"""给学生与课题组（或项目）的匹配度打分并排序。

用法:
  python fit_score.py --template > groups.json    打印可填写的模板
  python fit_score.py groups.json                 输出 Markdown：排名表 + 逐组明细
  python fit_score.py groups.json --json          输出 JSON，便于后续处理

打分规则见 references/fit-rubric.md。脚本只负责三件事：
按项目类型加权，对没有证据或只有单向交换的分数封顶，把结果排成可比较的表。
判断本身由使用者完成。只依赖 Python 标准库。
"""

import argparse
import json
import sys

DIMENSIONS = {
    "question": "科学问题",
    "method": "方法与技能",
    "preparation": "基础与准备度",
    "system": "区域/过程/尺度",
    "complement": "双向交换",
    "trajectory": "轨迹与目标",
}

# 权重是经验起点，不是统计结论。积累案例后按结果回调（见 fit-rubric.md）。
PROFILES = {
    "phd_position": {
        "label": "岗位制/导师制博士",
        "weights": {"question": 25, "method": 30, "preparation": 15,
                    "system": 10, "complement": 10, "trajectory": 10},
        "research": True,
    },
    "phd_committee": {
        "label": "委员会制博士",
        "weights": {"question": 30, "method": 20, "preparation": 20,
                    "system": 5, "complement": 10, "trajectory": 15},
        "research": True,
    },
    "msc_research": {
        "label": "研究型硕士",
        "weights": {"question": 20, "method": 20, "preparation": 30,
                    "system": 5, "complement": 5, "trajectory": 20},
        "research": True,
    },
    "msc_taught": {
        "label": "授课型硕士",
        "weights": {"question": 10, "method": 10, "preparation": 40,
                    "system": 5, "complement": 5, "trajectory": 30},
        "research": False,
    },
}

GATES = {
    "recruiting": "本季招人",
    "funding": "经费来源",
    "degree": "学历/学分要求",
    "language": "语言要求",
    "deadline": "截止日期",
    "supervisor": "导师有资格且在岗",
    "eligibility": "国籍/签证/涉密限制",
}

STATUS = {"pass": "通过", "unknown": "待确认", "fail": "不满足"}

CAP_ONE_SIDE = 2.5   # 只有一边有证据时，最高给 2.5
CAP_NO_SIDE = 1.0    # 两边都没有证据时，最高给 1
CAP_ONE_WAY = 3.0    # 双向交换只写得出一行时，最高给 3

LEVELS = {
    "A": "A 强耦合，重点投",
    "B": "B 有耦合，可以投",
    "C": "C 弱耦合，先搭桥",
    "D": "D 不耦合，不建议投",
}


def template():
    return {
        "applicant": "学生称呼，可以留空",
        "groups": [{
            "name": "导师 / 课题组 / 项目",
            "profile": "phd_position（可选: " + " / ".join(PROFILES) + "）",
            "exchange": {"you_give": "你带给组里的一项能力", "you_get": "组里能教你的一样东西"},
            "gates": {k: {"status": "unknown", "note": v} for k, v in GATES.items()},
            "dimensions": {
                k: {"score": 0,
                    "applicant_evidence": ["事实表编号，如 F2"],
                    "group_evidence": ["论文/项目/招生启事 + 年份 + 链接"],
                    "note": v}
                for k, v in DIMENSIONS.items()
            },
        }],
    }


def fail(message):
    print(f"输入有误：{message}", file=sys.stderr)
    sys.exit(2)


def clean_list(value):
    if value is None:
        return []
    if isinstance(value, str):
        value = [value]
    return [str(v).strip() for v in value if str(v).strip()]


def score_group(group):
    name = group.get("name") or "未命名"
    key = group.get("profile", "phd_position")
    if key not in PROFILES:
        fail(f"「{name}」的 profile 是 {key!r}，应为 {', '.join(PROFILES)} 之一")
    profile = PROFILES[key]

    gates = {}
    for gate, label in GATES.items():
        entry = (group.get("gates") or {}).get(gate) or {}
        if isinstance(entry, str):
            entry = {"status": entry}
        status = entry.get("status", "unknown")
        if status not in STATUS:
            fail(f"「{name}」的硬门槛「{label}」状态是 {status!r}，应为 pass / unknown / fail")
        gates[gate] = {"label": label, "status": status, "note": entry.get("note", "")}

    exchange = group.get("exchange")
    give = str((exchange or {}).get("you_give") or "").strip()
    get = str((exchange or {}).get("you_get") or "").strip()
    one_way = exchange is not None and not (give and get)

    dims, total, supported = [], 0.0, 0
    for dim, label in DIMENSIONS.items():
        entry = (group.get("dimensions") or {}).get(dim)
        if entry is None:
            fail(f"「{name}」缺少维度「{label}」（{dim}）")
        try:
            raw = float(entry.get("score"))
        except (TypeError, ValueError):
            fail(f"「{name}」的「{label}」分数不是数字")
        if not 0 <= raw <= 5:
            fail(f"「{name}」的「{label}」分数 {raw} 超出 0–5")
        mine = clean_list(entry.get("applicant_evidence"))
        theirs = clean_list(entry.get("group_evidence"))
        weight = profile["weights"][dim]
        if mine and theirs:
            used, capped = raw, False
            supported += weight
        else:
            cap = CAP_ONE_SIDE if (mine or theirs) else CAP_NO_SIDE
            used, capped = min(raw, cap), raw > cap
        if dim == "complement" and one_way and used > CAP_ONE_WAY:
            used, capped = CAP_ONE_WAY, True
        total += weight * used / 5
        dims.append({"key": dim, "label": label, "weight": weight, "raw": raw,
                     "used": used, "capped": capped, "loss": weight * (5 - used) / 5,
                     "applicant_evidence": mine, "group_evidence": theirs,
                     "note": entry.get("note", "")})

    by_key = {d["key"]: d for d in dims}
    failed = [g["label"] for g in gates.values() if g["status"] == "fail"]
    unknown = [g["label"] for g in gates.values() if g["status"] == "unknown"]

    # 先取整再定档，表里显示的分数和档位才对得上。一两分的差别没有意义。
    total = int(total + 0.5 + 1e-9)
    if total >= 80:
        level = "A"
    elif total >= 65:
        level = "B"
    elif total >= 50:
        level = "C"
    else:
        level = "D"
    reasons = []
    if one_way:
        missing = "两行都没写" if not (give or get) else ("没写你带给组里什么" if not give else "没写组里带给你什么")
        reasons.append(f"双向交换{missing}，这一项最高给 3 分")
    if profile["research"] and level == "A" and (
            by_key["question"]["used"] < 3.5 or by_key["method"]["used"] < 3):
        level = "B"
        reasons.append("总分够 A，但科学问题或方法这一项偏弱，降为 B")
    if failed:
        level = "D"
        reasons.append("硬门槛不满足：" + "、".join(failed))

    if supported >= 85:
        confidence = "高"
    elif supported >= 60:
        confidence = "中"
    else:
        confidence = "低"

    # 最强一项只从有双边证据且不低于 3 分的维度里选。最大缺口是加权失分最多的一项。
    solid = [d for d in dims if d["applicant_evidence"] and d["group_evidence"] and d["used"] >= 3]
    best = max(solid, key=lambda d: (d["used"], d["weight"])) if solid else None
    gap = max(dims, key=lambda d: d["loss"])
    return {
        "name": name, "profile": key, "profile_label": profile["label"],
        "score": total, "level": level,
        "level_label": "D 门槛不满足，不建议投" if failed else LEVELS[level],
        "confidence": confidence, "evidence_coverage": supported,
        "failed_gates": failed, "unknown_gates": unknown, "reasons": reasons,
        "strongest": best["label"] if best else "—", "gap": gap["label"] if gap["loss"] > 0 else "—",
        "you_give": give, "you_get": get,
        "gates": gates, "dimensions": dims,
    }


def cell(text):
    return str(text).replace("|", "/").replace("\n", " ").strip() or "—"


def to_markdown(applicant, results):
    out = ["# 课题组匹配排名" + (f"：{applicant}" if applicant else ""), "",
           "匹配分表示你的材料和课题组有多合，不是录取概率。", "",
           "| 排名 | 课题组 | 匹配分 | 建议 | 把握 | 最强一项 | 最大缺口 | 投之前要确认 |",
           "|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(results, 1):
        out.append("| " + " | ".join([
            str(i), cell(r["name"]), str(r["score"]), r["level_label"], r["confidence"],
            r["strongest"], r["gap"], "、".join(r["unknown_gates"]) or "无"]) + " |")
    for r in results:
        out += ["", f"## {r['name']}", "",
                f"{r['profile_label']}，匹配分 {r['score']}，{r['level_label']}，"
                f"把握{r['confidence']}（{r['evidence_coverage']}% 的权重有双边证据）"]
        if r["you_give"] or r["you_get"]:
            out += ["", f"- 你带给组里：{cell(r['you_give'])}", f"- 组里带给你：{cell(r['you_get'])}"]
        out += [f"- 注意：{reason}" for reason in r["reasons"]]
        out += ["", "| 维度 | 权重 | 得分 | 你的证据 | 课题组证据 | 说明 |", "|---|---|---|---|---|---|"]
        for d in r["dimensions"]:
            shown = f"{d['used']:g}/5"
            if d["capped"]:
                shown += f"（原 {d['raw']:g}，已封顶）"
            out.append("| " + " | ".join([
                d["label"], str(d["weight"]), shown,
                cell("；".join(d["applicant_evidence"]) or "缺"),
                cell("；".join(d["group_evidence"]) or "缺"),
                cell(d["note"])]) + " |")
        out += ["", "| 硬门槛 | 状态 | 说明 |", "|---|---|---|"]
        for g in r["gates"].values():
            out.append(f"| {g['label']} | {STATUS[g['status']]} | {cell(g['note'])} |")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description="课题组匹配度打分与排序")
    parser.add_argument("file", nargs="?", help="填好的 JSON 文件")
    parser.add_argument("--template", action="store_true", help="打印空白模板")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    if args.template:
        print(json.dumps(template(), ensure_ascii=False, indent=2))
        return
    if not args.file:
        parser.error("需要一个 JSON 文件，或加 --template 先生成模板")
    try:
        with open(args.file, encoding="utf-8-sig") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        fail(f"找不到文件 {args.file}")
    except json.JSONDecodeError as error:
        fail(f"JSON 格式不对（第 {error.lineno} 行）：{error.msg}")

    groups = data.get("groups") or []
    if not groups:
        fail("groups 是空的")
    results = [score_group(g) for g in groups]
    results.sort(key=lambda r: (bool(r["failed_gates"]), -r["score"]))
    if args.json:
        print(json.dumps({"applicant": data.get("applicant", ""), "results": results},
                         ensure_ascii=False, indent=2))
    else:
        print(to_markdown(data.get("applicant") or "", results))


if __name__ == "__main__":
    main()
