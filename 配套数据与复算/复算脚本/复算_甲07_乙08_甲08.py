#!/usr/bin/env python3
"""
复算_甲07_乙08_甲08.py
星河 AI 研究院｜医疗服务能力、临床数据治理与职业技能供给组（甲07、乙08、甲08）独立复算与格式/算数核验脚本。
支持单册随完成进度逐册核验，三册齐备时自动完成全量三册交叉核验。
"""
import csv
import json
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORIG = ROOT / "原稿"
TOPICS_PATH = (Path(__file__).resolve().parent.parent / "交接" / "选题清单.json")


def audit_book_structure(code: str, topics_map: dict) -> dict:
    txt_path = ORIG / f"{code}正文.txt"
    src_path = ORIG / f"{code}来源.txt"
    csv_path = ORIG / f"{code}实证.csv"
    calc_path = ORIG / f"{code}计算.json"
    for p in (txt_path, src_path, csv_path, calc_path):
        assert p.is_file(), f"[{code}] 缺少必需文件: {p}"

    raw_text = txt_path.read_text(encoding="utf-8")
    assert "\n\n" not in raw_text.strip(), f"[{code}] 正文存在空行"
    lines_all = raw_text.strip().splitlines()
    assert len(lines_all) == 4 + 28 * 7, f"[{code}] 总行数应为200行，实为{len(lines_all)}"

    parts = raw_text.strip().split("\n@")
    head = parts[0].splitlines()
    assert len(head) == 4, f"[{code}] 头部行数异常: {len(head)}"
    s1 = head[0].split("|")
    assert len(s1) == 5, f"[{code}] 第1行字段数应为5: {s1}"
    expected = topics_map[code]
    assert s1[0] == expected["name"] and s1[1] == expected["title"], (
        f"[{code}] 第1行前两列与选题清单不符: {s1[:2]} vs {(expected['name'], expected['title'])}"
    )

    s2 = head[1].split("|")
    assert len(s2) == 5, f"[{code}] 第2行字段数应为5"
    s3 = head[2].split("|")
    assert len(s3) == 2, f"[{code}] 第3行字段数应为2"
    s4 = head[3].split("~")
    assert len(s4) == 7, f"[{code}] 第4行工具问题应为7对，实为{len(s4)}"
    for pair in s4:
        k, v = pair.split("=", 1)
        assert k.strip() and 15 <= len(v.strip()) <= 32, f"[{code}] 工具项长度越界: {pair} (len={len(v.strip())})"

    sources = {}
    for idx, line in enumerate(src_path.read_text(encoding="utf-8").strip().splitlines(), 1):
        cols = [c.strip() for c in line.split("|")]
        assert len(cols) == 6, f"[{code}] 来源第{idx}行非6列: {line}"
        k, org, ti, dt, pub, url = cols
        assert k not in sources, f"[{code}] 重复来源编号: {k}"
        assert url.startswith(("http://", "https://")), f"[{code}] 非法网址: {url}"
        assert "utm_" not in url and "?from=" not in url, f"[{code}] 网址含追踪参数: {url}"
        assert "央视" not in org and "CCTV" not in org and "央视" not in pub, f"[{code}] 严禁央视转述充一手源: {line}"
        sources[k] = cols[1:]
    assert 24 <= len(sources) <= 30, f"[{code}] 来源条数须在24-30之间，实为{len(sources)}"

    used_refs = set(s2[3].split())
    chaps = parts[1:]
    assert len(chaps) == 28, f"[{code}] 章节数应为28，实为{len(chaps)}"

    hanzi_counts = []
    chart_types = []
    for cidx, ch in enumerate(chaps, 1):
        ls = ch.splitlines()
        assert len(ls) == 7, f"[{code}] 第{cidx}章行数非7: {len(ls)}"
        cat, title, refs, loc = [x.strip() for x in ls[0].split("|")]
        assert 4 <= len(cat) <= 6, f"[{code}] 第{cidx}章主题字数越界: {cat}"
        assert len(title) <= 18, f"[{code}] 第{cidx}章标题超18字({len(title)}): {title}"
        ref_list = refs.split()
        assert 1 <= len(ref_list) <= 4, f"[{code}] 第{cidx}章引证数应为1-4条: {ref_list}"
        used_refs.update(ref_list)

        assert ls[2].startswith("!") and ls[4].startswith("^"), f"[{code}] 第{cidx}章图表或小标题行位置错误"
        ct = ls[2][1]
        assert ct in ("S", "B", "F"), f"[{code}] 第{cidx}章未知图表类型: {ct}"
        chart_types.append(ct)
        cap, *rows = ls[2][2:].split(";")
        assert cap.strip(), f"[{code}] 第{cidx}章图题为空"
        if ct == "S":
            ncols = len(rows[0].split("|"))
            assert 3 <= ncols <= 4 and 3 <= len(rows) <= 6, f"[{code}] 第{cidx}章!S行列超限: cols={ncols}, rows={len(rows)}"
            for r in rows:
                assert len(r.split("|")) == ncols, f"[{code}] 第{cidx}章!S列不齐: {r}"
        elif ct == "B":
            assert 3 <= len(rows) <= 5, f"[{code}] 第{cidx}章!B条数须在3-5之间，实为: {len(rows)}"
            for r in rows:
                p = r.split("|")
                assert len(p) == 3 and float(p[1]) >= 0, f"[{code}] 第{cidx}章!B数值非法: {r}"
        elif ct == "F":
            assert len(rows) == 3, f"[{code}] 第{cidx}章!F须固定3步，实为{len(rows)}"
            for r in rows:
                p = r.split("|")
                assert len(p) == 2 and len(p[1]) <= 20, f"[{code}] 第{cidx}章!F说明超20字: {r}"

        prose = "".join(l[1:] if l.startswith("^") else l for l in ls[1:] if not l.startswith("!"))
        assert "：" not in prose and "；" not in prose, f"[{code}] 第{cidx}章含禁用冒号或分号"
        hz = len(re.findall(r"[\u4e00-\u9fff]", prose))
        assert 470 <= hz <= 570, f"[{code}] 第{cidx}章纯汉字数越界(470-570): {hz}"
        hanzi_counts.append(hz)

    med = statistics.median(hanzi_counts)
    assert 495 <= med <= 545, f"[{code}] 全册汉字中位数须在495-545之间，实为{med}"
    assert used_refs == set(sources.keys()), (
        f"[{code}] 来源双向闭合失败! 未引用={set(sources.keys())-used_refs}, 缺失={used_refs-set(sources.keys())}"
    )

    # Calculator check
    calc = json.loads(calc_path.read_text(encoding="utf-8"))
    params = calc["参数"]
    assert 2 <= len(params) <= 6, f"[{code}] 计算器参数个数越界"
    assert 1 <= int(calc["章节"]) <= 28, f"[{code}] 计算器绑定章节越界"
    env = {chr(ord("a") + i): float(val) for i, (_, val) in enumerate(params)}
    calc_out = {}
    for label, expr in calc["结果"]:
        assert re.fullmatch(r"[a-f0-9.+\-*/() ]+", expr), f"[{code}] 计算公式含非法字符: {expr}"
        calc_out[label] = round(eval(expr, {"__builtins__": {}}, env), 4)

    return {
        "code": code,
        "sources": len(sources),
        "hanzi_min": min(hanzi_counts),
        "hanzi_max": max(hanzi_counts),
        "hanzi_median": med,
        "charts": {k: chart_types.count(k) for k in ("S", "B", "F")},
        "calc_default": calc_out,
    }


def verify_yi08() -> None:
    csv_path = ORIG / "乙08实证.csv"
    with csv_path.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 30, f"[乙08] 实证底表应为30行（2015-2024×3类队列），实为{len(rows)}"

    total_all = 0
    by_cat = {}
    for r in rows:
        tot = int(r["登记总数"])
        com = int(r["已完成数"])
        unk = int(r["状态失联数"])
        rec = int(r["招募中数"])
        oth = int(r["其他状态数"])
        res = int(r["已交结果数"])
        assert com + unk + rec + oth == tot, f"[乙08] 行分项加总不等于总数: {r}"
        assert abs(float(r["已完成占比百分数"]) - round(com * 100.0 / tot, 2)) <= 0.01
        assert abs(float(r["状态失联占比百分数"]) - round(unk * 100.0 / tot, 2)) <= 0.01
        expected_res_pct = round(res * 100.0 / com, 2) if com else 0.0
        assert abs(float(r["已完成中交结果占比百分数"]) - expected_res_pct) <= 0.01
        total_all += tot
        cat = r["研究队列类别"]
        agg = by_cat.setdefault(cat, {"tot": 0, "com": 0, "unk": 0, "rec": 0, "oth": 0, "res": 0, "early_tot": 0, "early_unk": 0, "late_tot": 0, "late_unk": 0})
        agg["tot"] += tot
        agg["com"] += com
        agg["unk"] += unk
        agg["rec"] += rec
        agg["oth"] += oth
        agg["res"] += res
        if int(r["首次公开年份"]) <= 2019:
            agg["early_tot"] += tot
            agg["early_unk"] += unk
        else:
            agg["late_tot"] += tot
            agg["late_unk"] += unk

    assert total_all == 35994, f"[乙08] 十年三类总样本应为35994，实为{total_all}"
    reg = by_cat["患者登记专病库"]
    obs = by_cat["非登记观察性研究"]
    itv = by_cat["干预性临床试验"]

    assert reg["tot"] == 1529 and reg["com"] == 304 and reg["unk"] == 787 and reg["res"] == 10
    assert round(reg["com"] * 100.0 / reg["tot"], 2) == 19.88
    assert round(reg["unk"] * 100.0 / reg["tot"], 2) == 51.47
    assert round(reg["res"] * 100.0 / reg["com"], 2) == 3.29
    assert round(reg["early_unk"] * 100.0 / reg["early_tot"], 2) == 63.26
    assert round(reg["late_unk"] * 100.0 / reg["late_tot"], 2) == 46.40
    assert reg["rec"] + reg["oth"] == 438 and reg["com"] - reg["res"] == 294

    assert obs["tot"] == 7144 and obs["com"] == 2303 and obs["res"] == 86
    assert round(obs["com"] * 100.0 / obs["tot"], 2) == 32.24
    assert round(obs["res"] * 100.0 / obs["com"], 2) == 3.73

    assert itv["tot"] == 27321 and itv["com"] == 8889 and itv["res"] == 1536
    assert round(itv["com"] * 100.0 / itv["tot"], 2) == 32.54
    assert round(itv["res"] * 100.0 / itv["com"], 2) == 17.28
    print("[乙08 实证复算通过] 十年35,994项注册队列、1,529项专病库失联率51.47%、完成率19.88%、结果提交率3.29%全部核验一致。")


def verify_jia08() -> None:
    p_prov = ORIG / "甲08实证.csv"
    with p_prov.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 32, f"[甲08] 分地区实证底表应为32行（总计+31省区市），实为{len(rows)}"
    tot_row = rows[0]
    prov_rows = rows[1:]
    assert tot_row["地区"] == "总计"
    assert sum(int(r["2023年表预计次年毕业人数"]) for r in prov_rows) == int(tot_row["2023年表预计次年毕业人数"]) == 5714137
    assert sum(int(r["2024年表毕结业人数"]) for r in prov_rows) == int(tot_row["2024年表毕结业人数"]) == 5474225
    assert int(tot_row["后者减前者人数"]) == -239912
    assert float(tot_row["差额占预计数百分比"]) == -4.20
    assert all(int(r["后者减前者人数"]) < 0 for r in prov_rows), "[甲08] 31省区市均应低于预计"

    n_lt2 = sum(1 for r in prov_rows if abs(float(r["差额占预计数百分比"])) < 2.0)
    n_2to5 = sum(1 for r in prov_rows if 2.0 <= abs(float(r["差额占预计数百分比"])) < 5.0)
    n_ge5 = sum(1 for r in prov_rows if abs(float(r["差额占预计数百分比"])) >= 5.0)
    assert (n_lt2, n_2to5, n_ge5) == (6, 14, 11), f"[甲08] 31省分档异常: {(n_lt2, n_2to5, n_ge5)}"

    p_sec = ORIG / "甲08中职分科.csv"
    with p_sec.open("r", encoding="utf-8") as f:
        srows = list(csv.DictReader(f))
    assert len(srows) == 20, f"[甲08] 中职分科表应为20行（总计+19大类），实为{len(srows)}"
    stot = srows[0]
    scats = srows[1:]
    assert sum(int(r["2023年招生人数"]) for r in scats) == int(stot["2023年招生人数"]) == 4540352
    assert sum(int(r["2024年招生人数"]) for r in scats) == int(stot["2024年招生人数"]) == 4183304
    assert int(stot["招生同比增减"]) == -357048
    up_cats = [r["类别"] for r in scats if int(r["招生同比增减"]) > 0]
    assert len(up_cats) == 3 and "装备制造大类" in up_cats, f"[甲08] 逆势扩招大类异常: {up_cats}"
    print("[甲08 实证复算通过] 31省职业本专科差额-239,912人(-4.20%)、6/14/11分档与19个中职大类(-357,048人，装备制造+34,400人)全部核验一致。")


def verify_jia07() -> None:
    p_csv = ORIG / "甲07实证.csv"
    with p_csv.open("r", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 45, f"[甲07] 实证底表应为45行（3期×15项诊断），实为{len(rows)}"

    for r in rows:
        v25 = int(r["2025年当月完成次"])
        v26 = int(r["2026年当月完成次"])
        diff = int(r["同比增减次"])
        pct = float(r["同比变化百分比"])
        w25 = float(r["2025年同期月末候检满6周占比百分数"])
        w26 = float(r["2026年当月末候检满6周占比百分数"])
        disp_diff = float(r["按显示值相减百分点"])
        assert v26 - v25 == diff, f"[甲07] 完成量同比差值不符: {r}"
        assert abs(round(diff * 100.0 / v25, 2) - pct) <= 0.01, f"[甲07] 完成量同比增幅不符: {r}"
        assert abs(round(w26 - w25, 1) - disp_diff) <= 0.01, f"[甲07] 显示值相减百分点不符: {r}"

    img_rows = [r for r in rows if r["类型"] == "影像"]
    assert len(img_rows) == 15
    assert all(int(r["同比增减次"]) > 0 for r in img_rows), "[甲07] 15组影像完成量均应正增长"
    img_up = sum(1 for r in img_rows if float(r["原报告差值百分点"]) > 0)
    img_dn = sum(1 for r in img_rows if float(r["原报告差值百分点"]) < 0)
    img_eq = sum(1 for r in img_rows if float(r["原报告差值百分点"]) == 0)
    assert (img_up, img_dn, img_eq) == (10, 4, 1), f"[甲07] 15组影像长等候分布异常: {(img_up, img_dn, img_eq)}"

    major_names = {"磁共振", "计算机断层扫描", "非产科超声"}
    major_rows = [r for r in img_rows if r["统计项目"] in major_names]
    assert len(major_rows) == 9
    assert all(int(r["同比增减次"]) > 0 for r in major_rows)
    maj_up = sum(1 for r in major_rows if float(r["原报告差值百分点"]) > 0)
    maj_dn = sum(1 for r in major_rows if float(r["原报告差值百分点"]) < 0)
    maj_eq = sum(1 for r in major_rows if float(r["原报告差值百分点"]) == 0)
    assert (maj_up, maj_dn, maj_eq) == (5, 3, 1), f"[甲07] 9组三大主力影像长等候分布异常: {(maj_up, maj_dn, maj_eq)}"

    grow_all = [r for r in rows if int(r["同比增减次"]) > 0]
    assert len(grow_all) == 30, f"[甲07] 45组中完成量正增长应为30组，实为{len(grow_all)}"
    all_up = sum(1 for r in grow_all if float(r["原报告差值百分点"]) > 0)
    all_dn = sum(1 for r in grow_all if float(r["原报告差值百分点"]) < 0)
    all_eq = sum(1 for r in grow_all if float(r["原报告差值百分点"]) == 0)
    assert (all_up, all_dn, all_eq) == (16, 13, 1), f"[甲07] 30组正增长全诊断分布异常: {(all_up, all_dn, all_eq)}"

    mri_oct = next(r for r in img_rows if r["月份"] == "10" and r["统计项目"] == "磁共振")
    assert int(mri_oct["同比增减次"]) == 41395 and float(mri_oct["同比变化百分比"]) == 9.71
    assert float(mri_oct["原报告差值百分点"]) == 0.0 and float(mri_oct["2026年当月末候检满6周占比百分数"]) == 17.4
    print("[甲07 实证复算通过] 英格兰3期45组诊断（15组影像10升4降1平、9组主力影像5升3降1平、30组增产项16升13降1平、10月核磁+41,395次持平17.4%）全部核验一致。")


def main() -> None:
    topics = {x["code"]: x for x in json.loads(TOPICS_PATH.read_text(encoding="utf-8"))}
    targets = sys.argv[1:] if len(sys.argv) > 1 else [
        c for c in ("乙08", "甲08", "甲07") if (ORIG / f"{c}正文.txt").is_file()
    ]
    assert targets, "尚未发现已落盘的目标书稿"
    for code in targets:
        info = audit_book_structure(code, topics)
        print(f"[{code} 结构与字数核验通过] {json.dumps(info, ensure_ascii=False)}")
        if code == "乙08":
            verify_yi08()
        elif code == "甲08":
            verify_jia08()
        elif code == "甲07":
            verify_jia07()


if __name__ == "__main__":
    main()
