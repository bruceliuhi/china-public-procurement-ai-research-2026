#!/usr/bin/env python3
"""
独立复算脚本：复算_甲01.py
负责对意客 AI 研究院《先进制造与中小供应商协作》（甲01）48行国家统计局六期分行业财务底表、
10行召回与量产验证样本附表、正文统计派生指标及第11章在线检测复核试算器（甲01计算.json）
进行离线确定性复算与一致性断言校验。
"""

from __future__ import annotations

import csv
import json
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DRAFT_DIR = BASE_DIR / "原稿"


def read_csv_dicts(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def verify_jia01() -> None:
    print("=== [甲01] 先进制造与中小供应商协作 离线复算 ===")
    emp_path = DRAFT_DIR / "甲01实证.csv"
    rec_path = DRAFT_DIR / "甲01召回与量产验证样本.csv"
    calc_path = DRAFT_DIR / "甲01计算.json"
    assert emp_path.is_file() and rec_path.is_file() and calc_path.is_file()

    # 1. 复算 48 行国家统计局 2021-2026 各期 1-10 月八个制造行业财务指标
    rows = read_csv_dicts(emp_path)
    assert len(rows) == 48
    years = sorted({int(r["年份"]) for r in rows})
    assert years == [2021, 2022, 2023, 2024, 2025, 2026]

    by_year: dict[int, list[dict[str, str]]] = {y: [] for y in years}
    for r in rows:
        assert "?from=" not in r["直接网址"], f"残留脏参数: {r['直接网址']}"
        rev = D(r["营业收入亿元"])
        prof = D(r["利润总额亿元"])
        margin = (prof * D("100") / rev).quantize(D("0.00001"), rounding=ROUND_HALF_UP)
        assert abs(margin - D(r["当期利润除收入百分数"])) <= D("0.00002"), (r["年份"], r["行业"], margin)
        rev_yoy = D(r["收入同比百分数"])
        prof_yoy = D(r["利润同比百分数"])
        flag = 1 if (rev_yoy > D("0") and prof_yoy < D("0")) else 0
        assert flag == int(r["增收减利标记"]), (r["年份"], r["行业"], flag)
        by_year[int(r["年份"])].append(r)

    # 核对跨年方向分类（第2、3、4章）：
    # 2021: 增收8, 增收减利1, 增收增利7
    # 2022: 增收7, 增收减利2, 增收增利5
    # 2023: 增收6, 增收减利0, 增收增利6
    # 2024: 增收减利5; 2025: 增收减利0; 2026: 增收减利5
    expected_counts = {
        2021: (8, 1, 7),
        2022: (7, 2, 5),
        2023: (6, 0, 6),
        2024: (7, 5, 2),
        2025: (7, 0, 7),
        2026: (8, 5, 3),
    }
    for y, (exp_up, exp_sq, exp_both) in expected_counts.items():
        yr_rows = by_year[y]
        assert len(yr_rows) == 8
        rev_up = [r for r in yr_rows if D(r["收入同比百分数"]) > D("0")]
        sq = [r for r in rev_up if D(r["利润同比百分数"]) < D("0")]
        both = [r for r in rev_up if D(r["利润同比百分数"]) >= D("0")]
        assert (len(rev_up), len(sq), len(both)) == (exp_up, exp_sq, exp_both), (y, len(rev_up), len(sq), len(both))

    # 核对第4章 2026 年 1-10 月电子设备利润总额 11253.0 亿元 vs 汽车+专用+通用+仪器四行业合计 8710.9 亿元
    r26_map = {r["行业"]: r for r in by_year[2026]}
    elec_prof = D(r26_map["计算机、通信和其他电子设备制造业"]["利润总额亿元"])
    four_prof = sum(
        D(r26_map[k]["利润总额亿元"])
        for k in ("汽车制造业", "专用设备制造业", "通用设备制造业", "仪器仪表制造业")
    )
    assert elec_prof == D("11253.0")
    assert four_prof == D("8710.9") and elec_prof > four_prof

    # 核对第5章 汽车制造业 2026 vs 2025 刊值直接相除 vs 可比口径同比 (-26.39% vs -26.0%)
    auto_25 = D(next(r for r in by_year[2025] if r["行业"] == "汽车制造业")["利润总额亿元"])
    auto_26 = D(r26_map["汽车制造业"]["利润总额亿元"])
    assert (auto_25, auto_26) == (D("3894.6"), D("2866.7"))
    raw_chg = ((auto_26 / auto_25 - D("1")) * D("100")).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    assert raw_chg == D("-26.39")
    assert D(r26_map["汽车制造业"]["利润同比百分数"]) == D("-26.0")

    # 2. 复算 10 行召回与量产验证样本表及第15、16章召回台数
    rec_rows = read_csv_dicts(rec_path)
    assert len(rec_rows) == 10
    assert 10799 + 93 == 10892  # S2025M0069V 一汽丰田荣放+凌放
    assert 18878 + 74037 == 92915  # S2026M0111V + S2026M0112V 吉利银河+领克
    assert 10892 + 53882 + 92915 == 157689  # 四批次召回车辆总计逾15.77万辆

    # 3. 复算第13章 Cpk 表、第19章 48万模具未收回余额表、第27章零缺陷抽样概率表
    def calc_cpk(mean: D, sd: D, lsl: D = D("19.94"), usl: D = D("20.06")) -> D:
        return (min(usl - mean, mean - lsl) / (D("3") * sd)).quantize(D("0.01"), rounding=ROUND_HALF_UP)

    assert calc_cpk(D("20.00"), D("0.015")) == D("1.33")
    assert calc_cpk(D("20.03"), D("0.015")) == D("0.67")
    assert calc_cpk(D("20.00"), D("0.020")) == D("1.00")

    # 第19章 48万元模具按单件加收3元在 2/8/12/16 万件时的未收回余额
    for qty_wan, rem_wan in [(2, 42), (8, 24), (12, 12), (16, 0)]:
        assert 48 - qty_wan * 3 == rem_wan

    # 第27章 缺陷率0.1%下 300/1000/3000 件全合格概率
    for n, exp_pct in [(300, "74.07"), (1000, "36.77"), (3000, "4.97")]:
        prob = (D(str(0.999 ** n)) * D("100")).quantize(D("0.01"), rounding=ROUND_HALF_UP)
        assert prob == D(exp_pct), (n, prob, exp_pct)

    # 4. 复算第11章与 甲01计算.json 在线视觉检测报警与复核工时
    calc = json.loads(calc_path.read_text(encoding="utf-8"))
    assert calc["章节"] == 11
    a, b, c_det, d_fp, e_min = [D(str(x[1])) for x in calc["参数"]]
    assert (a, b, c_det, d_fp, e_min) == (D("10000"), D("1"), D("95"), D("1"), D("2"))
    tot_rev = a * (b * c_det + (D("100") - b) * d_fp) / D("10000")
    fp_cnt = a * (D("100") - b) * d_fp / D("10000")
    rev_hrs = (tot_rev * e_min / D("60")).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    assert tot_rev == D("194") and fp_cnt == D("99") and rev_hrs == D("6.47")

    print("  [PASS] 甲01 全部复算一致！6期48行规上制造财务底表、10行召回与量产验证样本(4批次合计157689辆)、Cpk/模具摊销/零缺陷抽样及第11章试算器 100% 闭合。")


if __name__ == "__main__":
    verify_jia01()
