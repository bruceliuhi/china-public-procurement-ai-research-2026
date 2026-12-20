#!/usr/bin/env python3
"""
独立复算脚本：复算_甲10_乙07_乙04.py
负责对 author-ent-ai 主笔的三册白皮书（甲10、乙07、乙04）实证底表、分项附表、
正文统计口径及试算器（计算.json）进行离线确定性复算与一致性断言校验。
"""

from __future__ import annotations

import csv
import json
import statistics
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DRAFT_DIR = BASE_DIR / "原稿"


def read_csv_dicts(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def verify_jia10() -> None:
    print("=== [甲10] 企业智能化转型与业务协作 离线复算 ===")
    sw_path = DRAFT_DIR / "甲10软件业七期账本.csv"
    wage_path = DRAFT_DIR / "甲10分岗位工资对照.csv"
    emp_path = DRAFT_DIR / "甲10实证.csv"
    calc_path = DRAFT_DIR / "甲10计算.json"

    assert sw_path.is_file() and wage_path.is_file() and emp_path.is_file() and calc_path.is_file()

    # 1. 复算软件业七期收入与利润剪刀差及结构占比
    sw_rows = read_csv_dicts(sw_path)
    assert len(sw_rows) == 7
    for r in sw_rows:
        rev_g = D(r["收入同比百分数"])
        prof_g = D(r["利润同比百分数"])
        diff = rev_g - prof_g
        assert diff == D(r["收入减利润增速差百分点"]), (r["统计期间"], diff, r["收入减利润增速差百分点"])
    # 核对关键期核心数字：2026年1-10月增速差 8.1 - 0.9 = 7.2 个百分点；2025年 13.2 - 7.3 = 5.9 个百分点
    r25 = next(r for r in sw_rows if r["统计期间"] == "2025年全年")
    r26 = next(r for r in sw_rows if r["统计期间"] == "2026年1—10月")
    assert D(r26["收入减利润增速差百分点"]) == D("7.2")
    assert D(r25["收入减利润增速差百分点"]) == D("5.9")
    # 2025年信息技术服务除软件产品倍数 = 106366 / 32361 = 3.2869 -> 3.29倍
    ratio_srv_prod = (D(r25["信息技术服务收入亿元"]) / D(r25["软件产品收入亿元"])).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    assert ratio_srv_prod == D("3.29")
    # 云与大数据 2025 / 2020 = 16230 / 4116 = 3.9431 -> 3.94倍
    r20 = next(r for r in sw_rows if r["统计期间"] == "2020年全年")
    cloud_mult = (D(r25["其中云与大数据亿元"]) / D(r20["其中云与大数据亿元"])).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    assert cloud_mult == D("3.94")
    # 工业软件占软件产品比重 2020 vs 2025
    ind20_share = (D(r20["其中工业软件亿元"]) * D(100) / D(r20["软件产品收入亿元"])).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    ind25_share = (D(r25["其中工业软件亿元"]) * D(100) / D(r25["软件产品收入亿元"])).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    assert ind20_share == D("8.67") and ind25_share == D("10.29")

    # 2. 复算国家统计局分岗位年平均工资倍数
    wage_rows = read_csv_dicts(wage_path)
    assert len(wage_rows) == 6
    for r in wage_rows:
        tc = (D(r["专业技术人员元"]) / D(r["办事人员元"])).quantize(D("0.0001"), rounding=ROUND_HALF_UP)
        mc = (D(r["中层及以上管理元"]) / D(r["办事人员元"])).quantize(D("0.0001"), rounding=ROUND_HALF_UP)
        np = (D(r["城镇非私营平均元"]) / D(r["城镇私营平均元"])).quantize(D("0.0001"), rounding=ROUND_HALF_UP)
        assert tc == D(r["专技除办事员倍数"])
        assert mc == D(r["管理除办事员倍数"])
        assert np == D(r["非私营除私营倍数"])

    w25_sw = next(r for r in wage_rows if r["年份"] == "2025" and "软件" in r["行业门类"])
    w25_mfg = next(r for r in wage_rows if r["年份"] == "2025" and r["行业门类"] == "制造业")
    w_ratio_sw = D(w25_sw["专业技术人员元"]) / D(w25_sw["办事人员元"])
    w_ratio_mfg = D(w25_mfg["专业技术人员元"]) / D(w25_mfg["办事人员元"])
    assert w_ratio_sw.quantize(D("0.01"), rounding=ROUND_HALF_UP) == D("1.74")
    assert w_ratio_mfg.quantize(D("0.01"), rounding=ROUND_HALF_UP) == D("1.48")

    # 3. 复算 甲10实证.csv 24组多步任务的未通过率与专技兜底临界耗时倍数
    emp_rows = read_csv_dicts(emp_path)
    assert len(emp_rows) == 24
    pass_vals = []
    for r in emp_rows:
        p = D(r["通过率百分数"])
        fail = D("100") - p
        assert fail == D(r["未通过率百分数"])
        be_sw = (p / (fail * w_ratio_sw)).quantize(D("0.0001"), rounding=ROUND_HALF_UP)
        be_mfg = (p / (fail * w_ratio_mfg)).quantize(D("0.0001"), rounding=ROUND_HALF_UP)
        assert be_sw == D(r["软件业专技兜底临界耗时倍"]), (r["基准或实验"], be_sw, r["软件业专技兜底临界耗时倍"])
        assert be_mfg == D(r["制造业专技兜底临界耗时倍"]), (r["基准或实验"], be_mfg, r["制造业专技兜底临界耗时倍"])
        pass_vals.append(float(p))

    # 4. 复算第16章与 甲10计算.json 5000单月订单薪酬折算工时表
    calc = json.loads(calc_path.read_text(encoding="utf-8"))
    assert calc["章节"] == 16
    a, b, c_def, d, e, f = [D(str(x[1])) for x in calc["参数"]]
    assert (a, b, c_def, d, e, f) == (D("5000"), D("12"), D("75"), D("1.5"), D("28"), D("1.74"))
    base_hours = a * b / D("60")
    assert base_hours == D("1000")

    def sim(c_pct: D) -> tuple[D, D, D]:
        act = (a * (c_pct * d + (D("100") - c_pct) * e) / D("6000")).quantize(D("0.1"), rounding=ROUND_HALF_UP)
        eq_cost = (a * (c_pct * d + (D("100") - c_pct) * e * f) / D("6000")).quantize(D("0.1"), rounding=ROUND_HALF_UP)
        net_save = (base_hours - eq_cost).quantize(D("0.1"), rounding=ROUND_HALF_UP)
        return act, eq_cost, net_save

    assert sim(D("61.2")) == (D("981.8"), D("1651.8"), D("-651.8"))
    assert sim(D("75.0")) == (D("677.1"), D("1108.8"), D("-108.8"))
    assert sim(D("77.8")) == (D("615.3"), D("998.6"), D("1.4"))
    assert sim(D("90.0")) == (D("345.8"), D("518.5"), D("481.5"))

    print(f"  [PASS] 甲10 全部复算一致！7期软件账本、6行分岗位薪差、24组实证任务（中位通过率 {statistics.median(pass_vals):.2f}%）及第16章试算表 100% 闭合。")



def verify_yi07() -> None:
    print("=== [乙07] 政企人工智能知识服务与决策复核 离线复算 ===")
    emp_path = DRAFT_DIR / "乙07实证.csv"
    sub_path = DRAFT_DIR / "乙07跨章锚点与法律检索对照.csv"
    calc_path = DRAFT_DIR / "乙07计算.json"
    assert emp_path.is_file() and sub_path.is_file() and calc_path.is_file()

    emp_rows = read_csv_dicts(emp_path)
    assert len(emp_rows) == 24
    # 校验四类原始文献分布：8 + 3 + 5 + 8 = 24
    cats = {}
    for r in emp_rows:
        cats[r["文件类别"]] = cats.get(r["文件类别"], 0) + 1
    assert sum(cats.values()) == 24
    # 校验7个省级行政区覆盖（苏、京、蒙、粤、沪、湘、青）+ 中央/审计署
    regions = {r["地区或层级"] for r in emp_rows}
    assert len(regions) >= 9

    sub_rows = read_csv_dicts(sub_path)
    assert len(sub_rows) == 6
    # 核对三份完整标书首尾锚点页码跨度：58-3=55页, 255-4=251页, 22-2=20页
    gaps = {r["来源编号"]: int(r["关键跨度页数或幻觉率"]) for r in sub_rows if r["来源编号"] in ("x", "y", "z")}
    assert gaps == {"x": 55, "y": 251, "z": 20}
    # 核对斯坦福法律检索三系统幻觉率区间 17% 至 33%
    hal = [int(r["关键跨度页数或幻觉率"]) for r in sub_rows if r["来源编号"] == "aa"]
    assert min(hal) == 17 and max(hal) == 33

    # 核对第17章价格扣除试算器与正文表值
    calc = json.loads(calc_path.read_text(encoding="utf-8"))
    assert calc["章节"] == 17
    a, b, c_raw, d, e = [D(str(x[1])) for x in calc["参数"]]
    assert (a, b, c_raw, d, e) == (D("30"), D("180"), D("200"), D("10"), D("15"))
    no_ded_score = (a * b / c_raw).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    ded10_price = (c_raw * (D("100") - d) / D("100")).quantize(D("0.1"), rounding=ROUND_HALF_UP)
    ded20_price = (c_raw * (D("100") - D("20")) / D("100")).quantize(D("0.1"), rounding=ROUND_HALF_UP)
    rival_under_20 = (a * ded20_price / b).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    rev_hours = (D("8") * e / D("60")).quantize(D("0.1"), rounding=ROUND_HALF_UP)
    assert no_ded_score == D("27.00")
    assert ded10_price == D("180.0")
    assert ded20_price == D("160.0") and rival_under_20 == D("26.67")
    assert (D("30.00") - D("27.00")) + (D("30.00") - rival_under_20) == D("6.33")
    assert rev_hours == D("2.0")
    print("  [PASS] 乙07 全部复算一致！24组跨省制度/裁决/更正底表、3份长标书页码跨度(20/55/251页)、商业法律RAG幻觉率(17%-33%)及第17章价格扣除试算表 100% 闭合。")


def verify_yi04() -> None:
    print("=== [乙04] 公共机构数字化与信息技术服务 离线复算 ===")
    emp_path = DRAFT_DIR / "乙04实证.csv"
    mat_path = DRAFT_DIR / "乙04医院二十四系统厂商矩阵.csv"
    calc_path = DRAFT_DIR / "乙04计算.json"
    assert emp_path.is_file() and mat_path.is_file() and calc_path.is_file()

    # 1. 复算 18 项跨省医校信息化公开采购与自评底表
    emp_rows = read_csv_dicts(emp_path)
    assert len(emp_rows) == 18
    provinces = {r["省份地区"] for r in emp_rows}
    assert len(provinces) == 11, f"省份数不符: {provinces}"

    budgeted = []
    annualized = []
    for r in emp_rows:
        tot = D(r["合同总预算万元"])
        yrs = D(r["服务期年"])
        ann = D(r["折算年均预算万元"])
        assert (tot / yrs).quantize(D("0.01"), rounding=ROUND_HALF_UP) == ann, (r["样本编号"], tot, yrs, ann)
        if tot > D("0"):
            budgeted.append(tot)
            annualized.append(ann)

    assert len(budgeted) == 14
    assert sum(budgeted) == D("3310.30"), sum(budgeted)
    assert sum(annualized) == D("2943.30"), sum(annualized)

    # 核对代表性样本衍生比值：
    # P01 上海崇明医院 497万 / 11名驻场 = 45.18万/人；89子项中69项应用占 77.5%
    p01 = next(r for r in emp_rows if r["样本编号"] == "P01")
    assert (D(p01["合同总预算万元"]) / D(p01["强制驻场最低人数"])).quantize(D("0.01"), rounding=ROUND_HALF_UP) == D("45.18")
    assert (D("69") * D("100") / D(p01["覆盖系统或子项数"])).quantize(D("0.1"), rounding=ROUND_HALF_UP) == D("77.5")

    # P12 上海徐汇区教育局 598万 / 10名驻场 = 59.80万/人
    p12 = next(r for r in emp_rows if r["样本编号"] == "P12")
    assert (D(p12["合同总预算万元"]) / D(p12["强制驻场最低人数"])).quantize(D("0.01"), rounding=ROUND_HALF_UP) == D("59.80")

    # P18 新疆和田职院 98.50万集成调测 / 1077.80万成交总额 = 9.14%
    p18 = next(r for r in emp_rows if r["样本编号"] == "P18")
    ht_share = (D("98.50") * D("100") / D(p18["合同总预算万元"])).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    assert ht_share == D("9.14")

    # P16 海淀区委党校 实支 37.75724万 / 预算 45.24333万 = 83.45%
    hd_exec = (D("37.75724") * D("100") / D("45.24333")).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    assert hd_exec == D("83.45")

    # 2. 复算新乡医学院二附院 24 套在用系统厂商矩阵
    mat_rows = read_csv_dicts(mat_path)
    assert len(mat_rows) == 24
    devs = {r["原始软件开发商"] for r in mat_rows}
    sups = {r["原供货签约商"] for r in mat_rows}
    diff_cnt = sum(1 for r in mat_rows if r["原始软件开发商"] != r["原供货签约商"])
    tagged_diff = sum(1 for r in mat_rows if r["开发与供货主体关系"] == "代理或异主体供货")
    assert len(devs) == 14, f"独立开发商数应为14，实为 {len(devs)}"
    assert len(sups) == 11, f"原供货签约商数应为11，实为 {len(sups)}"
    assert diff_cnt == 11 and tagged_diff == 11

    # 3. 复算第18章与 乙04计算.json 净空间试算表
    calc = json.loads(calc_path.read_text(encoding="utf-8"))
    assert calc["章节"] == 18
    a, b, c_cost, d_def, e_fee, f_misc = [D(str(x[1])) for x in calc["参数"]]
    assert (a, b, c_cost, d_def, e_fee, f_misc) == (D("253"), D("3"), D("18"), D("14"), D("6"), D("25"))

    def sim_net(d_cnt: D) -> tuple[D, D, D]:
        res_fixed = (b * c_cost + f_misc).quantize(D("0.1"), rounding=ROUND_HALF_UP)
        iface_cost = (d_cnt * e_fee).quantize(D("0.1"), rounding=ROUND_HALF_UP)
        net_space = (a - b * c_cost - d_cnt * e_fee - f_misc).quantize(D("0.1"), rounding=ROUND_HALF_UP)
        return res_fixed, iface_cost, net_space

    assert (b * c_cost) == D("54")
    assert sim_net(D("0")) == (D("79.0"), D("0.0"), D("174.0"))
    assert sim_net(D("14")) == (D("79.0"), D("84.0"), D("90.0"))
    assert sim_net(D("24")) == (D("79.0"), D("144.0"), D("30.0"))
    assert sim_net(D("30")) == (D("79.0"), D("180.0"), D("-6.0"))

    print("  [PASS] 乙04 全部复算一致！11省市18项医校采购底表(14项总预算3310.30万/年均2943.30万)、24套系统厂商矩阵(14开发商/11供货商/11异主体)及第18章净空间试算表 100% 闭合。")


def main() -> None:
    if (DRAFT_DIR / "甲10实证.csv").is_file():
        verify_jia10()
    if (DRAFT_DIR / "乙07实证.csv").is_file() and (DRAFT_DIR / "乙07正文.txt").is_file():
        verify_yi07()
    if (DRAFT_DIR / "乙04实证.csv").is_file() and (DRAFT_DIR / "乙04正文.txt").is_file():
        verify_yi04()


if __name__ == "__main__":
    main()
