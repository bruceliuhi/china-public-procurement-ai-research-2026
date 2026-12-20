#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
复算脚本：意客 AI 研究院 甲01、乙03、乙05 三册实证底表与正文核心指标一键离线复算器。
严格核验公开数据底表与正文/图表中的所有统计数字、分母、中位数、差额及试算器公式。
"""

import csv
import datetime as dt
import json
import math
import statistics as st
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DRAFT_DIR = BASE_DIR / "原稿"


def verify_yi03():
    p_main = DRAFT_DIR / "乙03实证.csv"
    p_pmi = DRAFT_DIR / "乙03生产与新增需求.csv"
    p_calc = DRAFT_DIR / "乙03计算.json"
    assert p_main.is_file() and p_pmi.is_file() and p_calc.is_file(), "乙03 实证或计算文件缺失"

    rows = list(csv.DictReader(p_main.open(encoding="utf-8-sig")))
    assert len(rows) == 14, f"乙03实证行数应为14，实为{len(rows)}"

    budgets, awards, diffs, pcts, wk_counts = [], [], [], [], []
    pay_groups = {}
    reason_groups = {}

    for r in rows:
        t0 = dt.datetime.strptime(r["公告时间"], "%Y/%m/%d %H:%M")
        t1 = dt.datetime.strptime(r["报价截止"], "%Y/%m/%d %H:%M")
        hrs = int((t1 - t0).total_seconds() // 3600)
        assert hrs == 72 and int(r["报价窗口小时"]) == 72, f"{r['项目或服务编号']} 窗口非72小时"

        wk = 0
        d_cur = t0.date()
        while d_cur <= t1.date():
            if d_cur.weekday() >= 5:
                wk += 1
            d_cur += dt.timedelta(days=1)
        assert wk == int(r["触及周六日数未调整节假日"]), f"{r['项目或服务编号']} 周末天数不一致"
        wk_counts.append(wk)

        b = int(r["采购预算元"])
        a = int(r["成交金额元"])
        diff = b - a
        pct = diff * 100.0 / b
        assert diff == int(r["预算减成交元"]), f"{r['项目或服务编号']} 差额不一致"
        assert abs(pct - float(r["差额占预算百分数"])) < 1e-3, f"{r['项目或服务编号']} 差额百分比不一致"

        budgets.append(b)
        awards.append(a)
        diffs.append(diff)
        pcts.append(pct)

        pay = r["付款方式或计划"]
        pay_groups.setdefault(pay, [0, 0])
        pay_groups[pay][0] += 1
        pay_groups[pay][1] += a

        rsn = r["选择理由归类"]
        reason_groups[rsn] = reason_groups.get(rsn, 0) + 1

    tot_b = sum(budgets)
    tot_a = sum(awards)
    tot_diff = sum(diffs)
    weighted_pct = tot_diff * 100.0 / tot_b
    med_pct = st.median(pcts)
    mean_pct = st.mean(pcts)

    assert tot_b == 2117780
    assert tot_a == 1898726
    assert tot_diff == 219054
    assert abs(weighted_pct - 10.3436) < 1e-3
    assert abs(med_pct - 6.5263) < 1e-3
    assert abs(mean_pct - 11.8346) < 1e-3
    assert sum(1 for w in wk_counts if w > 0) == 9
    assert [wk_counts.count(0), wk_counts.count(1), wk_counts.count(2)] == [5, 4, 5]
    assert pay_groups["货到验收合格付全款"] == [7, 1005846]
    assert pay_groups["服务完成，验收合格后付全款"] == [7, 892880]
    assert reason_groups == {"总价最低": 12, "综合履约理由": 1, "技术方案与需求匹配": 1}

    # 核验13个月PMI表
    pmi_rows = list(csv.DictReader(p_pmi.open(encoding="utf-8-sig")))
    assert len(pmi_rows) == 13
    split_months = []
    for pr in pmi_rows:
        prod = float(pr["生产指数"])
        new_ord = float(pr["新订单指数"])
        gap = round(prod - new_ord, 1)
        assert abs(gap - float(pr["生产减新订单百分点"])) < 1e-6
        is_split = prod > 50.0 and new_ord < 50.0
        assert ("是" if is_split else "否") == pr["生产扩张新订单收缩"]
        if is_split:
            split_months.append(pr["统计月份"])
    assert split_months == ["2026年1月", "2026年5月", "2026年11月"]

    # 核验计算器默认输出
    calc = json.loads(p_calc.read_text(encoding="utf-8"))
    env = {chr(97 + i): float(v) for i, (_, v) in enumerate(calc["参数"])}
    r_vals = [round(eval(expr, {"__builtins__": {}}, env), 4) for _, expr in calc["结果"]]
    assert r_vals == [600.0, 800.0, 4000.0]

    print(
        f"[乙03 PASS] 14项竞价: 预算={tot_b}元, 成交={tot_a}元, 差额={tot_diff}元 "
        f"(加权={weighted_pct:.2f}%, 中位数={med_pct:.2f}%, 均值={mean_pct:.2f}%), "
        f"跨周末={sum(1 for w in wk_counts if w>0)}/14, PMI分裂月={split_months}"
    )


def verify_yi05():
    p_city = DRAFT_DIR / "乙05实证.csv"
    p_prov = DRAFT_DIR / "乙05三十一省区市.csv"
    p_calc = DRAFT_DIR / "乙05计算.json"
    assert p_city.is_file() and p_prov.is_file() and p_calc.is_file(), "乙05 实证或计算文件缺失"

    city_rows = list(csv.DictReader(p_city.open(encoding="utf-8-sig")))
    assert len(city_rows) == 51
    both = [r for r in city_rows if r["匹配状态"] == "两表均入榜"]
    single = [r for r in city_rows if r["匹配状态"] == "只在一表入榜"]
    assert len(both) == 49 and len(single) == 2
    for r in both:
        diff_rk = int(r["收入位次"]) - int(r["处理量位次"])
        assert diff_rk == int(r["收入名次减处理量名次"]), f"{r['城市原名']} 名次差不符"
    same_rank = [r["城市原名"] for r in both if int(r["收入名次减处理量名次"]) == 0]
    assert len(same_rank) == 7
    gap_ge10 = {r["城市原名"]: int(r["收入名次减处理量名次"]) for r in both if abs(int(r["收入名次减处理量名次"])) >= 10}
    assert gap_ge10 == {"厦门市": -14, "嘉兴市": -13, "绍兴市": 12, "临沂市": 11, "台州市": 10}
    by_city = {r["城市原名"]: r for r in city_rows}
    assert float(by_city["上海市"]["快递业务收入亿元"]) == 2713.3 and int(by_city["上海市"]["处理量位次"]) == 4
    assert float(by_city["广州市"]["快递处理量万件"]) == 2189848.6 and int(by_city["广州市"]["处理量位次"]) == 1
    assert float(by_city["金华（义乌）市"]["快递处理量万件"]) == 2155310.1 and int(by_city["金华（义乌）市"]["处理量位次"]) == 2
    assert by_city["常州市"]["收入位次"] == "44" and by_city["常州市"]["处理量位次"] == ""
    assert by_city["咸阳市"]["处理量位次"] == "47" and by_city["咸阳市"]["收入位次"] == ""

    prov_rows = list(csv.DictReader(p_prov.open(encoding="utf-8-sig")))
    assert len(prov_rows) == 31
    vol_faster = 0
    tot_legal = 0.0
    tot_act = 0.0
    tot_diff = 0.0
    muni_deliv = {}
    for r in prov_rows:
        f_u = round(float(r["2023年末法人单位万个"]), 1)
        a_u = round(float(r["2023年末产业活动单位万个"]), 1)
        diff_u = round(a_u - f_u, 1)
        assert abs(diff_u - float(r["两项刊载数之差万个"])) < 1e-6
        tot_legal += f_u
        tot_act += a_u
        tot_diff += diff_u
        rev_g = float(r["收入同比百分数"])
        vol_g = float(r["业务量同比百分数"])
        faster = vol_g > rev_g
        assert ("是" if faster else "否") == r["量增速高于收入增速"]
        if faster:
            vol_faster += 1
        else:
            assert r["省级地区"] == "湖南" and rev_g == 3.3 and vol_g == 2.5
        if r["2025直辖市处理量万件"]:
            proc_v = float(r["2025直辖市处理量万件"])
            biz_v = float(r["2025快递业务量万件"])
            deliv_v = round(proc_v - biz_v, 1)
            assert abs(deliv_v - float(r["2025直辖市推算投递量万件"])) < 1e-5
            muni_deliv[r["省级地区"]] = (biz_v, deliv_v, round(deliv_v / biz_v, 2))
    # 表7-1全国合计刊载值为3327.0万、3636.0万（差309.0万）；31省保留1位小数加总为3326.7万、3636.0万（四舍五入尾差0.3万）
    assert abs(round(tot_legal, 1) - 3326.7) < 1e-5
    assert abs(round(tot_act, 1) - 3636.0) < 1e-5
    assert abs(round(tot_diff, 1) - 309.3) < 1e-5
    assert vol_faster == 30
    assert muni_deliv["北京"] == (274458.9, 570641.4, 2.08)

    # 核验第22章计算器默认输出与敏感性情景表
    calc = json.loads(p_calc.read_text(encoding="utf-8"))
    assert calc["章节"] == 22
    env = {chr(97 + i): float(v) for i, (_, v) in enumerate(calc["参数"])}
    assert env == {"a": 330000.0, "b": 2800.0, "c": 300.0, "d": 150.0}
    r_vals = [round(eval(expr, {"__builtins__": {}}, env), 4) for _, expr in calc["结果"]]
    assert r_vals == [420000.0, 375000.0, 45000.0, 132.0]
    for d_test, exp_fly, exp_sta, exp_net in [
        (80, 224000.0, 354000.0, -130000.0),
        (132, 369600.0, 369600.0, 0.0),
        (150, 420000.0, 375000.0, 45000.0),
        (220, 616000.0, 396000.0, 220000.0),
    ]:
        e_t = dict(env, d=float(d_test))
        assert eval("b*d", {"__builtins__": {}}, e_t) == exp_fly
        assert eval("a+c*d", {"__builtins__": {}}, e_t) == exp_sta
        assert eval("(b-c)*d-a", {"__builtins__": {}}, e_t) == exp_net

    print(
        f"[乙05 PASS] 经普法人={tot_legal:.1f}万/活动单位={tot_act:.1f}万(差={tot_diff:.1f}万); "
        f"51城双榜重合49城、同名次7城、错位≥10名={gap_ge10}; "
        f"31省量快于收={vol_faster}/31; 计算器(第22章)={r_vals}"
    )


def verify_jia01():
    p_ind = DRAFT_DIR / "甲01实证.csv"
    if not p_ind.is_file():
        print("[甲01 SKIP] 尚未落盘，待写入后自动复算")
        return

    rows = list(csv.DictReader(p_ind.open(encoding="utf-8-sig")))
    assert len(rows) == 48
    by_year = {}
    for r in rows:
        y = int(r["年份"])
        rev = float(r["营业收入亿元"])
        prof = float(r["利润总额亿元"])
        rev_yoy = float(r["收入同比百分数"])
        prof_yoy = float(r["利润同比百分数"])
        margin = prof * 100.0 / rev
        assert abs(margin - float(r["当期利润除收入百分数"])) < 1e-3
        flag = 1 if (rev_yoy > 0 and prof_yoy < 0) else 0
        assert flag == int(r["增收减利标记"])
        by_year.setdefault(y, []).append((rev_yoy, prof_yoy, flag, r["行业"], prof))

    counts = {y: sum(x[2] for x in v) for y, v in sorted(by_year.items())}
    assert counts == {2021: 1, 2022: 2, 2023: 0, 2024: 5, 2025: 0, 2026: 5}
    print(f"[甲01 PASS] 6期×8行业=48行复算无误，各年增收减利行业数={counts}")


if __name__ == "__main__":
    verify_yi03()
    verify_yi05()
    verify_jia01()
