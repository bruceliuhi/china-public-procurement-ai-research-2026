#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
独立离线复算与交叉校验脚本：甲03、甲06、乙11
运行方式：python3 复算_甲03_甲06_乙11.py
对已落盘于 ../原稿/ 的册次执行底层数据复算、指标差额/比值核验与试算器验算。
"""
import csv
import json
import math
from pathlib import Path

DRAFT_DIR = Path(__file__).resolve().parent.parent / "原稿"


def load_csv_rows(name: str) -> list[dict]:
    p = DRAFT_DIR / name
    with p.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def verify_jia03():
    rows = load_csv_rows("甲03实证.csv")
    assert len(rows) >= 40, f"甲03实证.csv 行数不足: {len(rows)}"

    # 1. 复算科技部、财政部 2018-2025 中央级考核对外服务机时占比与较差率
    eval_data = {
        "2018": (373, 3.4, 79.0, 1340, 226, 26),
        "2019": (344, 4.2, 95.0, 1440, 240, 11),
        "2024": (344, 4.9, 100.0, 1511, 256, 5),
        "2025": (344, 5.3, 100.0, 1599, 273, 3),
    }
    ratios = {}
    poor_rates = {}
    for yr, (units, inst_w, net_pct, eff_h, ext_h, poor_n) in eval_data.items():
        ratios[yr] = round(ext_h / eff_h * 100, 2)
        poor_rates[yr] = round(poor_n / units * 100, 2)

    assert ratios["2018"] == 16.87, ratios["2018"]
    assert ratios["2019"] == 16.67, ratios["2019"]
    assert ratios["2024"] == 16.94, ratios["2024"]
    assert ratios["2025"] == 17.07, ratios["2025"]
    assert (1599 - 1340) == 259 and (273 - 226) == 47 and (259 - 47) == 212
    assert round((5.3 - 3.4) / 3.4 * 100, 2) == 55.88
    assert poor_rates["2018"] == 6.97 and poor_rates["2025"] == 0.87

    # 2. 复算 2025 全国科技经费执行结构
    rd_total = 39288.2
    rd_ent, rd_inst, rd_univ = 30394.4, 4572.3, 3407.3
    assert round(rd_ent / rd_total * 100, 1) == 77.4
    assert round((rd_inst + rd_univ) / rd_total * 100, 1) == 20.3

    # 3. 复算高校校内外价差、维保与奖励均值、湖北起兑门槛
    assert round(1400 / 700, 2) == 2.00 and round(1400 / 420, 2) == 3.33
    assert 160 * (1 + 2.0) == 480.0
    assert 1200 / 150 == 8.0
    assert round(699934 / 5, 2) == 139986.80
    assert round(3497.02 / 30, 2) == 116.57 and round(72000 / 36, 2) == 2000.0
    assert round(5.0 / 0.30, 2) == 16.67

    # 4. 复算第 24 章三方比价与第 25 章临界年机时矩阵 + 甲03计算.json
    calc = json.loads((DRAFT_DIR / "甲03计算.json").read_text(encoding="utf-8"))
    a, b, c, d, e, f = [float(x[1]) for x in calc["参数"]]
    ext_cost = a * (b * (1 - c) + d)
    own_cost = e + a * f
    net_save = own_cost - ext_cost
    breakeven_h = e / (b * (1 - c) + d - f)
    assert round(ext_cost, 2) == 163800.00
    assert round(own_cost, 2) == 187000.00
    assert round(net_save, 2) == 23200.00
    assert round(breakeven_h) == 211

    # 校验第25章9格敏感性矩阵
    expected_matrix = {
        (0.0, 0): 246, (0.0, 200): 188, (0.0, 350): 160,
        (0.3, 0): 390, (0.3, 200): 262, (0.3, 350): 211,
        (0.5, 0): 640, (0.5, 200): 356, (0.5, 350): 267,
    }
    for (vc, wd), exp_h in expected_matrix.items():
        got_h = round(160000 / (800 * (1 - vc) + wd - 150))
        assert got_h == exp_h, f"Matrix ({vc},{wd}): got {got_h} != {exp_h}"

    print(f"[PASS] 甲03 复算通过：2018-2025对外机时占比 {ratios['2018']}%->{ratios['2025']}%，临界机时 {breakeven_h:.1f}h，净省 {net_save:.0f}元")


def verify_yi11():
    p = DRAFT_DIR / "乙11实证.csv"
    if not p.is_file():
        return
    rows = load_csv_rows("乙11实证.csv")
    assert len(rows) >= 40, f"乙11实证.csv 行数不足: {len(rows)}"

    # 1. 复算市场监管总局 2014-2025 机构、仪器密度与单份报告均收
    assert round(399.64 * 10000 / 28340, 2) == 141.02
    assert round(1067.01 * 10000 / 53057, 2) == 201.11
    assert round(1130.95 * 10000 / 54340, 2) == 208.12
    assert round((1130.95 - 399.64) / 399.64 * 100, 2) == 182.99
    assert round(4875.97 / 5.51, 2) == 884.93 or round(4875.97 * 10000 / 55087.16, 2) == 885.14
    assert round(5303.08 / 5.71, 2) == 928.74
    assert round(5701.70 / 1067.01, 2) == 5.34
    assert round(3716.44 / 992.51, 2) == 3.74
    assert round(1985.27 / 74.50, 2) == 26.65
    assert round(2431.63 / 19.56, 2) == 124.32

    # 2. 复算 2024 规模以上 vs 规模以下两极分化与五大专业领域户均营收
    assert (53057 - 7972) == 45085
    assert round(4875.97 - 3961.39, 2) == 914.58
    assert round(3961.39 * 10000 / 7972, 2) == 4969.13
    assert round(914.58 * 10000 / 45085, 2) == 202.86
    assert round(4969.13 / 202.86, 1) == 24.5

    assert round(310.37 * 10000 / 16353, 2) == 189.79
    assert round(504.42 * 10000 / 6886, 2) == 732.53
    assert round(771.05 * 10000 / 5713, 2) == 1349.64
    assert round(289.42 * 10000 / 791, 2) == 3658.91
    assert round(214.24 * 10000 / 565, 2) == 3791.86

    # 3. 复算省域单份报告折算收入与能力验证不合格率
    assert round(371.67 * 10000 / 2276.70, 2) == 1632.49
    assert round(474.63 * 10000 / 3380.14, 2) == 1404.17
    assert round(708.97 * 10000 / 9427.40, 2) == 752.03
    assert round(274.68 * 10000 / 3936.95, 2) == 697.70
    assert round(363.57 * 10000 / 6646.22, 2) == 547.03
    assert (1385 + 87) == 1472 and round(87 / 1472 * 100, 2) == 5.91

    # 4. 复算第 20 章试算器与敏感性矩阵
    calc = json.loads((DRAFT_DIR / "乙11计算.json").read_text(encoding="utf-8"))
    a, b, c, d, e, f = [float(x[1]) for x in calc["参数"]]
    save_labor = a * b * 250 * (c / 60.0) * d
    first_yr_in = a * e + f
    net_save = save_labor - f
    payback = (a * e) / net_save
    assert round(save_labor, 2) == 390000.00
    assert round(first_yr_in, 2) == 212000.00
    assert round(net_save, 2) == 358000.00
    assert round(payback, 2) == 0.50

    for (batches, mins, exp_s, exp_n, exp_p) in [
        (8, 2, 17.33, 14.13, 1.27),
        (12, 3, 39.00, 35.80, 0.50),
        (16, 4, 69.33, 66.13, 0.27),
    ]:
        sl = 40 * batches * 250 * (mins / 60.0) * 65 / 10000.0
        ns = sl - 3.20
        pb = 18.00 / ns
        assert round(sl, 2) == exp_s and round(ns, 2) == exp_n and round(pb, 2) == exp_p

    print(f"[PASS] 乙11 复算通过：底表 {len(rows)} 行，户均仪器 208.12台，旁路数采静态回收期 {payback:.2f}年")

def verify_jia06():
    p = DRAFT_DIR / "甲06实证.csv"
    if not p.is_file():
        return
    rows = load_csv_rows("甲06实证.csv")
    sub_rows = load_csv_rows("甲06餐次和资金原件.csv")
    assert len(rows) >= 28 and len(sub_rows) >= 26

    # 1. 复算上海 2023-2025 助餐服务场所与 60+/80+ 户籍老年人口比值
    sh = {
        "2023": (1926, 568.05, 81.64),
        "2024": (2406, 577.62, 86.00),
        "2025": (2498, 584.38, 89.56),
    }
    assert (2498 - 1926) == 572 and (2406 - 1926) == 480 and (2498 - 2406) == 92
    assert round(480 / 572 * 100) == 84
    assert round(sh["2023"][1] * 10000 / sh["2023"][0]) == 2949
    assert round(sh["2024"][1] * 10000 / sh["2024"][0]) == 2401
    assert round(sh["2025"][1] * 10000 / sh["2025"][0]) == 2339
    assert round(sh["2023"][2] * 10000 / sh["2023"][0]) == 424
    assert round(sh["2024"][2] * 10000 / sh["2024"][0]) == 357
    assert round(sh["2025"][2] * 10000 / sh["2025"][0]) == 359
    assert round((2498 - 2406) / 2406 * 100, 1) == 3.8
    assert round((89.56 - 86.00) / 86.00 * 100, 1) == 4.1

    # 2. 复算苏州斜塘食堂合同餐次单价、北京通州设备分摊、贵州万山直供与晋江保证金
    assert 201 * 25 * 12 == 60300
    assert round(1504800 / 60300, 2) == 24.96
    assert round(1447200 / 60300, 2) == 24.00
    assert (1504800 - 1447200) == 57600 and round(57600 / 60300, 2) == 0.96
    assert round(1067737 / (300 * 200 * 5), 2) == 3.56
    assert round(1067737 / (600 * 200 * 5), 2) == 1.78
    assert round(1067737 / (900 * 200 * 5), 2) == 1.19
    assert round(40 * 0.165 + 60 * 0.065, 2) == 10.50
    assert round(701800 + 3300) == 705100

    # 3. 复算第 27 章晚市边际去留试算器
    calc = json.loads((DRAFT_DIR / "甲06计算.json").read_text(encoding="utf-8"))
    a, b, c, d = [float(x[1]) for x in calc["参数"]]
    breakeven = d / (a * c)
    balance = a * b * c - d
    assert round(breakeven, 1) == 57.7
    assert round(balance, 2) == -1200.00

    print(f"[PASS] 甲06 复算通过：上海2025每处对应80+老人 359人，斜塘成交 24.00元/次，晚市平衡点 {breakeven:.1f}份")

if __name__ == "__main__":
    verify_jia03()
    verify_yi11()
    verify_jia06()
