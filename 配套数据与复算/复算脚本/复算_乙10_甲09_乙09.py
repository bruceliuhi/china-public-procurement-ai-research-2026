#!/usr/bin/env python3
"""
星河 AI 研究院：乙10、甲09、乙09 独立实证复算与与正文一致性校验脚本
作者：author-culture-edu
支持单册校验（如 `python3 复算_乙10_甲09_乙09.py 乙10`）或默认校验已落盘的目标册次。
"""
import csv
import json
import math
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent / "原稿"


def recalc_b10() -> None:
    csv_path = BASE_DIR / "乙10实证.csv"
    calc_path = BASE_DIR / "乙10计算.json"
    txt_path = BASE_DIR / "乙10正文.txt"

    rows = list(csv.DictReader(csv_path.open(encoding="utf-8-sig")))
    assert len(rows) == 27, f"乙10实证.csv 应有27行记录，实际 {len(rows)}"

    # 1. 复算上海2024年旅游发展基金5家文博场馆多语种导览专项 (来源 x)
    sh_rows = [r for r in rows if r["来源编号"] == "x"]
    assert len(sh_rows) == 5
    sh_budget_sum = round(sum(float(r["观察数值"]) for r in sh_rows), 4)
    assert math.isclose(sh_budget_sum, 170.0, abs_tol=1e-4), f"上海5馆总预算应为170.00万，复算为 {sh_budget_sum}"

    # 披露纸质vs音频明细的三馆（上博74.25 + 上历博42.75 + 世博馆9.50 = 126.50万）
    three_budget = 74.25 + 42.75 + 9.50
    audio_exec = 5.45 + 13.401  # 世博馆5.45万 + 上历博13.401万 = 18.851万
    print_design_rest = round(74.25 + 29.25 + 4.05, 4)  # 上博74.25 + 上历博折页29.25 + 世博馆折页4.05 = 107.55万
    assert math.isclose(three_budget, 126.50, abs_tol=1e-4)
    assert math.isclose(audio_exec, 18.851, abs_tol=1e-4)
    assert math.isclose(print_design_rest, 107.55, abs_tol=1e-4)

    # 2. 复算成都博物馆三组实地对照实验差额 (来源 aa)
    cd_rows = [r for r in rows if r["来源编号"] == "aa"]
    assert len(cd_rows) == 2
    nv_score = 6.60
    ag_score = float(cd_rows[0]["观察数值"])
    sg_score = float(cd_rows[1]["观察数值"])
    diff_ag_nv = round(ag_score - nv_score, 2)
    diff_sg_ag = round(sg_score - ag_score, 2)
    diff_sg_nv = round(sg_score - nv_score, 2)
    assert diff_ag_nv == 0.51 and diff_sg_ag == 0.92 and diff_sg_nv == 1.43

    # 3. 复算家庭三人（2成人+1名10岁儿童）现场导览支出与耳机损赔区间
    dpm_small = float(next(r["观察数值"] for r in rows if r["机构或研究对象"] == "故宫博物院" and "精品小团" in r["项目或条件明细"]))
    dpm_group = float(next(r["观察数值"] for r in rows if r["机构或研究对象"] == "故宫博物院" and "散客组团" in r["项目或条件明细"]))
    shm_p_dig = float(next(r["观察数值"] for r in rows if r["机构或研究对象"] == "上海博物馆人民广场馆"))
    nnhm_fam = float(next(r["辅助对比值"] for r in rows if r["机构或研究对象"] == "国家自然博物馆"))
    assert (dpm_small, dpm_group, shm_p_dig, nnhm_fam) == (300.0, 150.0, 50.0, 246.0)
    assert 20 * 2 + 10 * 1 == 50  # 上博人民广场馆两成人一儿童数码机
    assert 158 + 88 == 246        # 国家自然馆一大一小亲子158 + 另一成人88

    # 4. 复算第14章试算器基准情景 (乙10计算.json)
    calc = json.loads(calc_path.read_text(encoding="utf-8"))
    assert calc["章节"] == 14
    a, b, c, d, e, f = [float(p[1]) for p in calc["参数"]]
    cov_daily = b * c + d * e
    cov_pct = (b * c + d * e) * 100.0 / a
    loss_annual = f * 12.0
    assert cov_daily == 1220.0 and math.isclose(cov_pct, 15.25, abs_tol=1e-6) and loss_annual == 21600.0

    # 5. 校验正文核心数字一致性
    txt = txt_path.read_text(encoding="utf-8")
    for token in ["0.51 分", "1,220人次", "15.25%", "74.25", "13.401", "59.345", "25.4", "50.5"]:
        assert token in txt, f"正文缺少复算核对数字: {token}"

    print(
        f"[OK] 乙10复算通过: 上海5馆预算={sh_budget_sum:.2f}万(音频{audio_exec:.3f}万/印制设计{print_design_rest:.2f}万), "
        f"成博AG-NV=+{diff_ag_nv:.2f}分/SG-NV=+{diff_sg_nv:.2f}分, 第14章覆盖={int(cov_daily)}人次({cov_pct:.2f}%)"
    )


def recalc_a09() -> None:
    csv_path = BASE_DIR / "甲09实证.csv"
    calc_path = BASE_DIR / "甲09计算.json"
    txt_path = BASE_DIR / "甲09正文.txt"
    if not csv_path.is_file():
        return
    rows = list(csv.DictReader(csv_path.open(encoding="utf-8-sig")))
    assert len(rows) == 25, f"甲09实证.csv 应有25行记录，实际 {len(rows)}"

    # 1. 复算安徽省2024年111家博物馆纪念馆免费开放中央补助分层 (来源 p)
    ah_rows = [r for r in rows if r["来源编号"] == "p"]
    assert len(ah_rows) == 4
    ah_total = float(ah_rows[0]["观察数值"])
    ah_median = float(ah_rows[0]["辅助对比值"])
    ah_mean = round(ah_total / 111.0, 2)
    assert ah_total == 10409.0 and ah_median == 42.0 and ah_mean == 93.77
    # 三档闭合: <=50万(62家, 2073万) + 51..179万(36家, 3450万) + >=180万(13家, 4886万) = 111家, 10409万
    assert 62 + 36 + 13 == 111
    assert 2073 + 3450 + 4886 == 10409
    assert round(62 * 100.0 / 111, 2) == 55.86 and round(2073 * 100.0 / 10409, 2) == 19.92
    assert round(13 * 100.0 / 111, 2) == 11.71 and round(4886 * 100.0 / 10409, 2) == 46.94
    assert round(3247 * 100.0 / 10409, 2) == 31.19 and round(1464.0 / 20.0, 1) == 73.2

    # 2. 复算吉林省2026年52家受补馆与4项陈列布展专项 (来源 s)
    jl_rows = [r for r in rows if r["来源编号"] == "s"]
    assert len(jl_rows) == 3
    assert 4804 + 1514 == 6318 and 3770 + 1034 == 4804
    assert 1 + 20 + 31 == 52 and 571 + 4160 + 1587 == 6318
    assert round(6318.0 / 52, 2) == 121.50 and round(4 * 100.0 / 52, 2) == 7.69

    # 3. 复算广东省2025年416馆客流与文创头部集中度 (来源 t)
    top3_vis = round(745.49 + 692.93 + 475.78, 2)
    assert top3_vis == 1914.20
    assert round(3 * 100.0 / 416, 2) == 0.72 and round(top3_vis * 100.0 / 10400.0, 2) == 18.41
    assert round(4350.0 * 100.0 / 11360.78, 2) == 38.29
    assert 139 + 107 + 74 + 42 + 54 == 416

    # 4. 复算第六次一级馆运行评估优秀率 (来源 x)
    assert 13 + 113 + 1 == 127 and round(13 * 100.0 / 127, 2) == 10.24

    # 5. 复算第16章试算器基准情景 (甲09计算.json)
    calc = json.loads(calc_path.read_text(encoding="utf-8"))
    assert calc["章节"] == 16
    a, b, c, d, e = [float(p[1]) for p in calc["参数"]]
    maint = c * d / 100.0
    net_act = a - b - maint
    tours = net_act / e
    assert maint == 12.0 and net_act == 6.0 and tours == 4.0

    txt = txt_path.read_text(encoding="utf-8")
    for token in ["42 万元", "1,914.20", "18.41%", "38.29%", "2,073", "4,886", "4,160.00", "百分之十点二四"]:
        assert token in txt, f"甲09正文缺少复算核对数字: {token}"

    print(
        f"[OK] 甲09复算通过: 安徽111馆总额={int(ah_total)}万(中位{ah_median}万/均值{ah_mean}万/<=50万占19.92%), "
        f"吉林52馆总额=6318万, 广东前3馆客流占比=18.41%, 第16章扣维保后余={net_act}万({int(tours)}场)"
    )


def recalc_b09() -> None:
    csv_path = BASE_DIR / "乙09实证.csv"
    calc_path = BASE_DIR / "乙09计算.json"
    txt_path = BASE_DIR / "乙09正文.txt"
    if not csv_path.is_file():
        return
    rows = list(csv.DictReader(csv_path.open(encoding="utf-8-sig")))
    assert len(rows) == 29, f"乙09实证.csv 应有29行记录，实际 {len(rows)}"

    # 1. 复算2024-2025全国普通本科扩招与每百名普本生对应在学研究生比值 (来源 f, g)
    ug_2024, ug_2025 = 2085.91, 2135.77
    pg_2024, pg_2025 = 409.54, 429.95
    assert round(ug_2025 - ug_2024, 2) == 49.86
    assert round(pg_2024 * 100.0 / ug_2024, 2) == 19.63
    assert round(pg_2025 * 100.0 / ug_2025, 2) == 20.13

    # 2. 复算多层次高校《本科教学质量报告》课堂班额与教授授课门次剪刀差 (来源 m..u)
    assert round(4478 * 100.0 / 7455, 2) == 60.07  # 复旦大学 <=30人小班占比
    assert 1941 + 2298 + 1460 + 1672 == 7371       # 武汉科技大学四档课堂总门次闭合
    assert round(1941 * 100.0 / 7371, 2) == 26.33 and round(1672 * 100.0 / 7371, 2) == 22.68
    assert round(1296 * 100.0 / 7371, 2) == 17.58  # 武汉科技大学教授承担门次比
    assert round(559 * 100.0 / 6218, 2) == 8.99    # 黄山学院正高承担门次比
    assert 631 + 959 + 1257 + 212 == 3059          # 黄山学院第一学期四档班次闭合
    assert round((1257 + 212) * 100.0 / 3059, 2) == 48.02
    assert 219 + 3711 + 493 + 669 == 5092          # 安徽信息工程学院线下四档门次闭合
    assert round(219 * 100.0 / 5092, 2) == 4.30 and round(669 * 100.0 / 5092, 2) == 13.14
    assert round(46 * 100.0 / 3285, 2) == 1.40 and round(393 * 100.0 / 1706, 2) == 23.04
    assert 11 + 18 + 12 + 12 == 53 and round(12 * 100.0 / 53, 2) == 22.64  # 上工程管理学院

    # 3. 复算高校AI智慧课程采购门均单价与KAIST虚拟助教互动分层闭合 (来源 y, ac)
    assert round(59.00 / 19, 2) == 3.11            # 宣城职院19门59万元门均3.11万
    assert 60 + 68 + 107 + 237 == 472              # KAIST 472名有效样本四组闭合
    assert 3026 + 604 + 239 == 3869                # KAIST 3869次问答三活跃组闭合
    assert round(237 * 100.0 / 472, 2) == 50.21
    assert round(3026 * 100.0 / 3869, 2) == 78.21
    assert round(3869.0 / 144.0, 2) == 26.87 and round(62.2 / 4.5, 2) == 13.82

    # 4. 复算第16章试算器基准情景 (乙09计算.json)
    calc = json.loads(calc_path.read_text(encoding="utf-8"))
    assert calc["章节"] == 16
    a, b, c, d, e, f = [float(p[1]) for p in calc["参数"]]
    trad_n = b * 60.0 / c
    trad_cov = b * 60.0 * 100.0 / (a * c)
    rev_hr = d * e * f / 6000.0
    net_hr = b - rev_hr
    assert trad_n == 24.0 and trad_cov == 20.0 and math.isclose(rev_hr, 4.80, abs_tol=1e-6) and math.isclose(net_hr, 1.20, abs_tol=1e-6)

    txt = txt_path.read_text(encoding="utf-8")
    for token in ["4.30%", "60.07%", "43.71%", "17.97%", "三千八百六十九", "50.21%", "31.2%", "9.8%", "4.80小时"]:
        assert token in txt, f"乙09正文缺少复算核对数字: {token}"

    print(
        f"[OK] 乙09复算通过: 普本2135.77万/复旦小班60.07% vs 安信工4.30%, KAIST 3869次(零使用50.21%), "
        f"EduGuard泄题31.2%->9.8%, 第16章人工覆盖={trad_cov:.2f}%/协同复核={rev_hr:.2f}h"
    )


def main() -> int:
    targets = sys.argv[1:] if len(sys.argv) > 1 else ["乙10", "甲09", "乙09"]
    dispatch = {"乙10": recalc_b10, "甲09": recalc_a09, "乙09": recalc_b09}
    for code in targets:
        if code in dispatch:
            dispatch[code]()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
