#!/usr/bin/env python3
"""申请文书提交前的机械检查。

用法:
  python ps_lint.py draft.md --max-words 1000 --must "Scripps" --avoid "WHOI" --avoid "Bergen"
  python ps_lint.py draft.docx --max-chars 4000
  python ps_lint.py draft.md --facts cruise-log.md    按事实表核对编号、旗标和能否公开
  python ps_lint.py draft.md --numbers               列出所有数字，逐个问三句（查数字用）
  python ps_lint.py draft.md --source-table          打印「句子 - 事实编号」对照表
  python ps_lint.py draft.md --strip final.md        去掉 [F1] 这类标签，另存提交稿

工作稿里，凡是写到经历、数字、成果的句子，在句末标上事实表编号。
F 开头是学生的事实，G 开头是课题组的事实，例如：
  I corrected a salinity drift of 0.05 at 60 m. [F1]
  Your 2025 paper found stronger mixing along eddy edges. [G2]
只要全文出现过一个标签，脚本就会检查哪些事实句没有标来源。
加 --facts 时再查一遍：编号在不在事实表里，质控旗标是不是 1，能不能公开。
事实表可以是 Markdown 表格或 CSV，表头要有「编号」和「旗标」。
同一个文件里如果有「不要再写」这一列的表（学生的专属检查），也会逐条查。

这些检查针对写作质量和事实来源，不判断文字是不是 AI 写的。
支持 .txt / .md / .docx，只依赖 Python 标准库。
"""

import argparse
import csv
import io
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree

# F = 学生的事实，G = 课题组的事实
TAG = re.compile(r"\s*\[([FG]\d+(?:\s*[,，、]\s*[FG]\d+)*)\]")
PLACEHOLDER = re.compile(
    r"【[^】]*】|［[^］]*］|\[(?![FG]\d)[^\]\n]*(?:待确认|TODO|TBC|name|school|university|professor|insert)[^\]\n]*\]"
    r"|\bTODO\b|\bTBC\b|\bXX+\b|\?\?+", re.I)

CLICHES = [
    (r"\bsince (?:my )?childhood\b|\bsince I was (?:a )?(?:child|kid|young|little)\b|\bfrom (?:a )?young age\b",
     "童年开场，换成一个具体的科学问题或观测异常"),
    (r"\b(?:deeply )?fascinated (?:by|with)\b|\bpassion(?:ate)?\b",
     "说热爱不如给证据：你为它做过什么"),
    (r"\b(?:ignited|sparked|kindled) my (?:interest|curiosity|passion)\b", "套话，直接写你发现了什么问题"),
    (r"\bprestigious\b|\bworld[- ](?:class|renowned|leading)\b|\brenowned\b", "夸学校不加分，写具体的人和工作"),
    (r"\bbroaden my horizons?\b|\bdream (?:school|program|university)\b", "套话，删"),
    (r"\bhard[- ]?working\b|\bteam (?:spirit|player)\b", "自评品质，换成一件事"),
    (r"\bsolid foundation\b|\blaid (?:a |the )?(?:solid )?foundation\b", "空话，写学了什么、用在哪里"),
    (r"\bmastered\b|\bproficient in\b|\bfamiliar with\b", "技能自评，换成用它做成了什么"),
    (r"\bI (?:firmly |strongly )?believe\b|\bI am confident\b", "表态句，删掉后意思通常不变"),
    (r"\bwith the (?:rapid )?development of\b|\bnowadays\b|\bas we all know\b", "中式开场，删"),
    (r"\bplays? an? (?:important|vital|crucial|key|significant) role\b", "没有信息量，写清楚它影响什么、多大"),
    (r"\bparticipated in\b|\bresponsible for\b|\binvolved in\b", "看不出你做了哪一步，换成具体动词"),
]

INFLATED = [
    (r"\bdelv(?:e|es|ed|ing)\b|\btapestry\b|\btestament to\b|\brealm of\b|\bembark(?:ed|ing)?\b", "空泛大词"),
    (r"\bpivotal\b|\bprofound(?:ly)?\b|\bunwavering\b|\bmultifaceted\b|\bintricate\b", "空泛形容词"),
    (r"\bat the intersection of\b|\bever[- ](?:evolving|changing)\b|\bcutting[- ]edge\b", "套路化表达"),
    (r"\bhoned my\b|\binstilled in me\b|\binvaluable\b|\bseamless(?:ly)?\b", "套路化表达"),
    (r"\bnot only\b.{0,120}\bbut also\b", "句式过重，拆成两句或只留重点"),
    (r"\bunderscor(?:e|es|ed|ing)\b|\bleverag(?:e|es|ed|ing)\b", "换成更直接的动词"),
    (r"\b(?:serves?|stands?|served|stood) as\b|\bboasts?\b", "直接写 is / has"),
    (r"\bit is (?:important|worth|crucial) (?:to note|noting|to mention)\b", "删掉，直接说后面的内容"),
    (r"\bin order to\b", "写 to"),
    (r",\s+(?:highlighting|ensuring|underscoring|showcasing|demonstrating|reflecting|enabling|fostering|emphasizing)\b",
     "句尾挂的 -ing 短语通常没有新信息，删掉或单独成句"),
    (r"\b(?:experts|scholars|scientists) (?:believe|agree|say)\b|\bstudies have shown\b", "写明是谁、哪一篇，否则删"),
    (r"\bshowcas(?:e|es|ed)\b|\bvibrant\b|\bthe landscape of\b", "空泛大词"),
]

DOMAIN = [
    (r"\bpsu\b", "盐度按 PSS-78 没有单位；用 TEOS-10 时写 Absolute Salinity (g/kg)"),
    (r"\b\d+(?:\.\d+)?[\s-]?(?:km|m|°|degree)s?[\s-]+(?:horizontal )?resolution\b",
     "说模式时写 grid spacing，有效分辨率比格距粗；说卫星产品可保留"),
    (r"\bprove[sdn]?\b", "观测和模式结果一般写 support / suggest / indicate"),
    (r"\bsignificant(?:ly)?\b", "做过统计检验才用；否则换成具体数字"),
    (r"\bnutrient salts?\b", "营养盐写 nutrients"),
    (r"\bmeteorological elements?\b", "气象要素写 meteorological variables"),
    (r"\bvoyages?\b", "科考航次写 cruise"),
    (r"\bnumerical modes?\b", "数值模式写 numerical model"),
    (r"\bre-analysis\b", "写成一个词 reanalysis"),
    (r"\breanalysis observations?\b", "再分析是模式加同化的产物，不是观测，写 reanalysis data"),
    (r"\b(?:colder|warmer|hotter|cooler) temperatures?\b", "温度用 lower / higher，水或空气才用 colder / warmer"),
    (r"\bSST temperature\b", "SST 已经含 temperature"),
    (r"\bmixing layer\b", "如果指混合层，写 mixed layer"),
    (r"\bbusiness (?:forecast|weather|department|system|model)\w*\b", "业务预报写 operational forecast"),
    (r"\bWeather Research and Forecast\b(?!ing)", "WRF 的全称是 Weather Research and Forecasting"),
    (r"\bEl Nino\b|\bLa Nina\b", "写 El Niño、La Niña"),
    (r"\bCelcius\b", "拼写是 Celsius"),
    (r"\beddys\b", "复数是 eddies"),
    (r"\bthe South Sea\b", "南海写 the South China Sea"),
    (r"\bfog and haze\b", "雾霾写 haze，或直接写 PM2.5 pollution"),
    (r"\bsource analysis\b", "源解析写 source apportionment"),
    (r"\b(?:diluted|dilute) water\b", "冲淡水写 river plume；长江冲淡水可写 Changjiang Diluted Water"),
    (r"\bwalking observations?\b", "走航观测写 underway measurements"),
    (r"\bclimate state\b", "气候态写 climatology"),
    (r"\bSCI\b|\bimpact factor\b|\bQ[1-4] journal\b", "写期刊名和发表状态，不写分区和影响因子"),
    (r"\b(?:985|211)\b|\bDouble First[- ]Class\b", "国外读者多半不认识，删或换说法"),
]

EMPTY_PRAISE = re.compile(
    r"\b(?:excellent|strong|solid|extensive|rich|comprehensive|outstanding|remarkable|superb|deep)\s+"
    r"(?:\w+\s+){0,2}(?:skills?|abilit(?:y|ies)|background|experience|knowledge|understanding)\b", re.I)

ZH_CLICHES = [
    (r"从小(?:就)?|自幼|儿时", "童年开场，换成一个具体的科学问题"),
    (r"浓厚的?兴趣|深深(?:地)?(?:热爱|吸引)|无比热爱", "说兴趣不如给证据"),
    (r"扎实的?(?:专业)?基础|吃苦耐劳|团队(?:合作|协作)精神|善于沟通", "自评套话，换成一件事"),
    (r"随着.{0,20}的(?:快速|迅速)?发展|众所周知|近年来", "套话开场，删"),
    (r"参与了|负责了|协助了", "看不出你做了哪一步，写清动作"),
    (r"掌握了|熟练(?:掌握|使用|运用)|精通", "技能自评，换成用它做成了什么"),
    (r"具有重要(?:的)?(?:科学|理论|现实)?意义", "没有信息量，写清楚影响什么"),
]

FACT_VERBS = re.compile(
    r"\bI (?:\w+ly )?(?:processed|analy[sz]ed|built|rebuilt|designed|ran|developed|wrote|led|collected|measured|"
    r"derived|compared|corrected|deployed|published|presented|identified|found|tested|calibrated|sampled|"
    r"implemented|created|re-?counted|traced|modified|changed|computed|estimated|validated|quantified|joined|sailed|"
    r"participated|assisted|helped|worked|used|mastered)\b")

ABBREVIATIONS = ["e.g.", "i.e.", "et al.", "Dr.", "Prof.", "Fig.", "vs.", "U.S.", "U.K.", "Ph.D.",
                 "M.Sc.", "B.Sc.", "M.S.", "B.S.", "approx.", "ca.", "cf.", "St.", "No."]


def read_text(path):
    path = Path(path)
    if not path.exists():
        print(f"找不到文件 {path}", file=sys.stderr)
        sys.exit(2)
    if path.suffix.lower() == ".docx":
        ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
        with zipfile.ZipFile(path) as archive:
            root = ElementTree.fromstring(archive.read("word/document.xml"))
        paragraphs = []
        for paragraph in root.iter(ns + "p"):
            paragraphs.append("".join(node.text or "" for node in paragraph.iter(ns + "t")))
        return "\n\n".join(paragraphs)
    return path.read_text(encoding="utf-8-sig")


def load_facts(path):
    """读事实表，返回 {编号: (旗标, 能否公开)}。支持 Markdown 表格和 CSV。"""
    text = read_text(path)
    if Path(path).suffix.lower() == ".csv":
        rows = [[cell.strip() for cell in row] for row in csv.reader(io.StringIO(text))]
    else:
        rows = [[cell.strip() for cell in line.strip().strip("|").split("|")]
                for line in text.split("\n") if line.strip().startswith("|")]
    facts, columns = {}, None
    for row in rows:
        if "编号" in row:
            columns = {
                "id": row.index("编号"),
                "flag": row.index("旗标") if "旗标" in row else None,
                "public": next((i for i, c in enumerate(row) if "公开" in c), None),
            }
            continue
        if not columns or len(row) <= columns["id"]:
            continue
        ids = re.fullmatch(r"[FG]\d+", row[columns["id"]])
        if not ids:
            continue

        def pick(key):
            index = columns[key]
            return row[index] if index is not None and index < len(row) else ""
        facts[ids.group(0)] = (pick("flag"), pick("public"))
    return facts


def load_rules(path):
    """读学生的专属检查表，返回 [(不要再写, 改成)]。表头要有「不要再写」。"""
    if Path(path).suffix.lower() == ".csv":
        return []
    rules, columns = [], None
    for line in read_text(path).split("\n"):
        if not line.strip().startswith("|"):
            columns = None
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if "不要再写" in cells:
            columns = (cells.index("不要再写"), cells.index("改成") if "改成" in cells else None)
            continue
        if columns is None or len(cells) <= columns[0]:
            continue
        phrase = cells[columns[0]].strip("`\"“”")
        if not phrase or set(phrase) <= set("-: "):
            continue
        advice = cells[columns[1]] if columns[1] is not None and columns[1] < len(cells) else ""
        rules.append((phrase, advice))
    return rules


def check_rules(plain, rules):
    problems = []
    for phrase, advice in rules:
        pattern = re.escape(phrase)
        if re.match(r"\w", phrase) and phrase.isascii():
            pattern = r"\b" + pattern
        if re.search(r"\w$", phrase) and phrase.isascii():
            pattern += r"\b"
        count = len(re.findall(pattern, plain, re.I))
        if count:
            problems.append(f"专属检查：“{phrase}”又出现了 {count} 次" + (f"，改成 {advice}" if advice else ""))
    return problems


NUMBER_WORDS = "two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twice|half|double|doubled|triple"
NUMBER = re.compile(
    r"\d[\d,.]*\d%?|\d%?|\b(?:" + NUMBER_WORDS + r")\b", re.I)


def number_table(raw):
    """列出带数字的句子。只含年份的句子跳过。"""
    rows = ["| 数字 | 句子 | 和什么比 | 样本和误差 | 还可能是别的原因吗 |", "|---|---|---|---|---|"]
    for paragraph in paragraphs_of(raw):
        for sentence in sentences_of(paragraph):
            clean = strip_tags(sentence)
            found = [n for n in NUMBER.findall(clean) if not re.fullmatch(r"(?:19|20)\d\d", n)]
            # 去掉 CO2、PM2.5、NO2 这类化学式里的数字
            formulas = re.findall(r"\b(?:CO|NO|SO|N|O|CH|PM|H)(\d[\d.]*)\b", clean)
            for item in formulas:
                if item in found:
                    found.remove(item)
            if found:
                rows.append(f"| {'、'.join(dedupe(found))} | {clean.replace('|', '/')} | | | |")
    return "\n".join(rows) if len(rows) > 2 else "稿子里没有数字。"


FLAG_NAMES = {"2": "待核实", "3": "可疑", "4": "不能用", "9": "缺测"}


def check_facts(raw, facts):
    """逐个核对稿子里用到的编号。返回必须改的问题。"""
    problems = []
    used = sorted(set(re.findall(r"[FG]\d+", " ".join(TAG.findall(raw)))), key=lambda x: (x[0], int(x[1:])))
    for tag in used:
        if tag not in facts:
            problems.append(f"稿子用了 {tag}，事实表里没有这一条")
            continue
        flag, public = facts[tag]
        code = re.match(r"\d", flag)
        if code and code.group(0) != "1":
            name = FLAG_NAMES.get(code.group(0), "未知")
            problems.append(f"{tag} 的旗标是 {code.group(0)}（{name}），核实成 1 才能进定稿")
        elif not code and tag.startswith("F"):
            problems.append(f"{tag} 还没打旗标")
        if re.match(r"不|否|先|待|未", public):
            problems.append(f"{tag} 现在还不能公开（{public}）")
    return problems


def paragraphs_of(text):
    """按空行分段；没有空行时按换行分段。跳过 Markdown 标题。"""
    text = text.replace("\r\n", "\n")
    blocks = re.split(r"\n\s*\n", text) if re.search(r"\n\s*\n", text) else text.split("\n")
    cleaned = [re.sub(r"\s*\n\s*", " ", b).strip() for b in blocks]
    return [b for b in cleaned if b and not b.startswith("#")]


def sentences_of(paragraph):
    """切句。句末标签 [F1] 归到它前面的句子。"""
    guarded = paragraph
    for item in ABBREVIATIONS:
        guarded = guarded.replace(item, item.replace(".", "\0"))
    guarded = re.sub(r"(?<=\d)\.(?=\d)", "\0", guarded)
    guarded = re.sub(r"\b([A-Z])\.(?=\s+[A-Z][a-z])", "\\1\0", guarded)
    pattern = re.compile(r".+?(?:[.!?。！？]+[\"”’)]*(?:\s*\[[FG]\d[^\]]*\])*(?=\s|$|[\u4e00-\u9fff])|$)", re.S)
    return [m.group(0).replace("\0", ".").strip() for m in pattern.finditer(guarded) if m.group(0).strip()]


def strip_tags(text):
    return TAG.sub("", text)


def words(text):
    return re.findall(r"[A-Za-z0-9]+(?:[-'’.][A-Za-z0-9]+)*", text)


def is_chinese(text):
    han = len(re.findall(r"[\u4e00-\u9fff]", text))
    return han > len(re.findall(r"[A-Za-z]+", text))


def clip(text, limit=110):
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit - 1] + "…"


def lint(raw, args):
    must, should, note = [], [], []
    paragraphs = paragraphs_of(raw)
    plain = strip_tags("\n\n".join(paragraphs))
    chinese = is_chinese(plain)
    tagged = bool(TAG.search(raw))

    han = len(re.findall(r"[\u4e00-\u9fff]", plain))
    word_count = len(words(plain))
    size = f"{han} 个汉字" if chinese else f"{word_count} 词"
    note.append(f"篇幅：{size}，{len(plain)} 字符（含空格），{len(paragraphs)} 段")

    counted = han if chinese else word_count
    if args.max_words and counted > args.max_words:
        must.append(f"超出字数上限：{counted} / {args.max_words}")
    if args.max_chars and len(plain) > args.max_chars:
        must.append(f"超出字符上限：{len(plain)} / {args.max_chars}")

    for match in PLACEHOLDER.finditer(raw):
        must.append(f"还有占位符没处理：{clip(match.group(0), 60)}")
    for name in args.must or []:
        if name.lower() not in plain.lower():
            must.append(f"全文没有出现目标名称「{name}」")
    for name in args.avoid or []:
        if name.lower() in plain.lower():
            must.append(f"出现了不该出现的名称「{name}」，可能是别的版本残留")

    no_digit_research = 0
    for index, paragraph in enumerate(paragraphs, 1):
        clean_paragraph = strip_tags(paragraph)
        sentences = sentences_of(paragraph)
        if not chinese and len(words(clean_paragraph)) > 230:
            should.append(f"第 {index} 段有 {len(words(clean_paragraph))} 词，读者容易跳过，考虑拆开")
        run = 0
        for sentence in sentences:
            clean = strip_tags(sentence)
            length = len(words(clean))
            has_digit = bool(re.search(r"\d", clean))
            if tagged and not TAG.search(sentence) and (has_digit or FACT_VERBS.search(clean)):
                must.append(f"第 {index} 段，事实句没有标来源：{clip(clean)}")
            if chinese:
                for pattern, advice in ZH_CLICHES:
                    for hit in re.finditer(pattern, clean):
                        should.append(f"第 {index} 段「{hit.group(0)}」：{advice}")
                continue
            for pattern, advice in CLICHES + INFLATED + DOMAIN:
                for hit in re.finditer(pattern, clean, re.I):
                    should.append(f"第 {index} 段 “{clip(hit.group(0), 50)}”：{advice}")
            praise = EMPTY_PRAISE.search(clean)
            if praise and not has_digit:
                should.append(f"第 {index} 段 “{praise.group(0)}”：自夸但同句没有证据")
            if length > 35:
                should.append(f"第 {index} 段有一句 {length} 词，拆开：{clip(clean, 80)}")
            run = run + 1 if re.match(r"I\b", clean) else 0
            if run == 3:
                should.append(f"第 {index} 段连续 3 句以 I 开头，换一句的主语")
        if not chinese and FACT_VERBS.search(clean_paragraph) and not re.search(r"\d", clean_paragraph):
            no_digit_research += 1
    if no_digit_research and not args.personal:
        should.append(f"有 {no_digit_research} 个讲研究经历的段落一个数字都没有，补规模、误差或数量")

    if args.facts:
        rules = load_rules(args.facts)
        must += check_rules(plain, rules)
        if rules:
            note.append(f"已按专属检查表查了 {len(rules)} 条")
    dashes = len(re.findall("[—–]", re.sub(r"(?<=\w)–(?=\w)", "", plain)))
    if not chinese and dashes > 2:
        should.append(f"破折号用了 {dashes} 次，多数可以换成句号或逗号")

    if not tagged:
        note.append("没有 [F1] 这类来源标签，跳过事实来源检查")
    elif args.facts:
        facts = load_facts(args.facts)
        if facts:
            must += check_facts(raw, facts)
            note.append(f"已和事实表核对，表里有 {len(facts)} 条")
        else:
            must.append(f"{args.facts} 里没找到带「编号」表头的事实表")
    return must, should, note


def dedupe(items):
    seen, out = set(), []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def source_table(raw):
    rows = ["| 句子 | 事实编号 |", "|---|---|"]
    for paragraph in paragraphs_of(raw):
        for sentence in sentences_of(paragraph):
            tags = TAG.findall(sentence)
            if tags:
                ids = "、".join(re.findall(r"[FG]\d+", " ".join(tags)))
                rows.append(f"| {strip_tags(sentence).replace('|', '/')} | {ids} |")
    return "\n".join(rows) if len(rows) > 2 else "没有找到 [F1] 这类标签。"


def main():
    parser = argparse.ArgumentParser(description="申请文书提交前检查")
    parser.add_argument("file")
    parser.add_argument("--max-words", type=int, help="词数上限（中文稿按汉字数）")
    parser.add_argument("--max-chars", type=int, help="字符数上限（含空格）")
    parser.add_argument("--must", action="append", help="必须出现的名称，可重复")
    parser.add_argument("--avoid", action="append", help="不能出现的名称（其他学校、其他导师），可重复")
    parser.add_argument("--personal", action="store_true", help="讲个人经历的文书，不要求每段有数字")
    parser.add_argument("--facts", metavar="FILE", help="事实表所在的文件，例如航次日志 cruise-log.md")
    parser.add_argument("--numbers", action="store_true", help="列出所有数字，供查数字用")
    parser.add_argument("--source-table", action="store_true", help="打印来源对照表")
    parser.add_argument("--strip", metavar="PATH", help="去掉来源标签后另存")
    args = parser.parse_args()

    raw = read_text(args.file)
    if args.source_table:
        print(source_table(raw))
        return
    if args.numbers:
        print(number_table(raw))
        return
    if args.strip:
        clean = re.sub(r"[ \t]+\n", "\n", strip_tags(raw)).strip() + "\n"
        Path(args.strip).write_text(clean, encoding="utf-8")
        print(f"已去掉来源标签，另存为 {args.strip}")
        return

    must, should, note = lint(raw, args)
    for title, items in (("必须改", must), ("建议改", should), ("供参考", note)):
        items = dedupe(items)
        print(f"## {title}（{len(items)}）")
        print("\n".join(f"- {item}" for item in items) if items else "- 无")
        print()
    sys.exit(1 if must else 0)


if __name__ == "__main__":
    main()
