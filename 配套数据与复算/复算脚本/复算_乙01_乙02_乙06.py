# coding: utf-8
"""
离线一键复算脚本：乙01、乙02、乙06
独立生成并校验三册实证底表及全部核心统计结论。
"""
import csv
import json
import re
import statistics
import collections
import datetime as dt
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path as P

OUT_DIR = P(__file__).resolve().parent.parent / "原稿"
REF_BASE = P("/Users/bruce/Developer/work/意客AI2026/研究产物/20261220-双研究院二十一册全新研究版/编制底稿")


def write_csv(name, headers, rows):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with (OUT_DIR / f"{name}.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)


def q4(val):
    return float(D(str(val)).quantize(D("0.0001"), rounding=ROUND_HALF_UP))


def q2(val):
    return float(D(str(val)).quantize(D("0.01"), rounding=ROUND_HALF_UP))


def run_yi01():
    print("=== 复算 乙01：中国政府采购与公共服务市场 ===")
    mof_raw = json.loads((REF_BASE / "交接/财政部六年取数底稿.json").read_text(encoding="utf-8"))
    rows = []
    steps = []
    parsed = []

    for i, item in enumerate(reversed(mof_raw)):
        y = 2020 + i
        src_id = chr(97 + i)
        t = "".join(item["fig"])
        assert str(y) in t[:12], f"年份不匹配: {y}"

        def grab(pat):
            m = re.search(pat, t)
            assert m, f"{y} 缺失字段: {pat}"
            return D(m.group(1))

        T = grab(r"全国政府采购规模为([\d.]+)亿元")
        after_ges = t.split("货物、工程、服务")[1]
        g_seg = after_ges.split("占全国")[0]
        G, E, S = map(D, re.findall(r"([\d.]+)亿元", g_seg))
        pG, pE, pS = map(D, re.findall(r"([\d.]+)%", after_ges.split("占全国政府采购规模")[1].split("。")[0]))

        org_seg = t.split("政府集中采购、部门集中采购、分散采购规模分别为")[1]
        C_gov, C_dep, C_dec = map(D, re.findall(r"([\d.]+)亿元", org_seg.split("占全国")[0]))
        p_gov, p_dep, p_dec = map(D, re.findall(r"([\d.]+)%", org_seg.split("占全国政府采购规模的")[1].split("。")[0]))

        way_seg = t.split("从采购方式")[1].split("。")[0]
        way_pcts = list(map(D, re.findall(r"([\d.]+)%", way_seg)))
        if "框架协议" in way_seg:
            # 2023: 公开、邀请、竞谈、磋商、询价、单一、框架
            # 2024/2025: 公开、邀请、竞谈、磋商、单一、询价、框架
            p_open = way_pcts[0]
            p_cs = way_pcts[3]
            p_fw = way_pcts[6]
        else:
            p_open = way_pcts[0]
            p_cs = way_pcts[3]
            p_fw = D("0")

        M = grab(r"授予中小微?企业合同金额为?([\d.]+)亿元")
        L = grab(r"授予小微企业合同金额为?([\d.]+)亿元")
        e_save = grab(r"节能[、]?节水产品([\d.]+)亿元")
        e_env = grab(r"优先采购环保产品([\d.]+)亿元")
        pub_date = t.split("发布日期：")[-1].strip()

        diff_sum = G + E + S - T
        assert abs(diff_sum) <= D("0.11") and L < M < T
        med = M - L
        non_sme = T - M
        r_sme = M / T
        r_mic_all = L / T
        r_mic_in = L / M

        cat_label = "中小微企业" if y == 2020 else "中小企业"
        rows.append([
            src_id, y, T, G, E, S, diff_sum,
            pG, pE, pS,
            C_gov, C_dep, C_dec, p_dec,
            p_open, p_cs, p_fw,
            M, L, med, non_sme,
            q4(r_sme * 100), q4(r_mic_all * 100), q4(r_mic_in * 100),
            cat_label, e_save, e_env,
            "财政部国库司", pub_date,
            f"{y}年全国政府采购简要情况，结构、组织形式、采购方式及政策功能段",
            item["url"]
        ])
        parsed.append((y, T, G, E, S, C_gov, C_dep, C_dec, M, L, med, non_sme, r_sme))

        if i > 0:
            py, pT, pG, pE, pS, _, _, pDec, pM, pL, pMed, pNon, pR = parsed[i - 1]
            scale_mid = (T - pT) * (pR + r_sme) / 2
            share_mid = (r_sme - pR) * (T + pT) / 2
            assert abs((scale_mid + share_mid) - (M - pM)) < D("0.000001")
            steps.append([
                f"{py}至{y}",
                T - pT, G - pG, E - pE, S - pS, C_dec - pDec,
                M - pM, L - pL, med - pMed, non_sme - pNon,
                q4((r_sme - pR) * 100),
                q4(scale_mid), q4(share_mid),
                q4((T - pT) * pR), q4((T - pT) * r_sme),
                "中点法：全国规模增减乘两年中小份额均值，份额增减乘两年全国规模均值；按原始金额相除复算"
            ])

    # 追加 2020至2025 五年累计结构跨度分解
    y0, T0, G0, E0, S0, _, _, Dec0, M0, L0, Med0, Non0, R0 = parsed[0]
    y5, T5, G5, E5, S5, _, _, Dec5, M5, L5, Med5, Non5, R5 = parsed[-1]
    sc_all = (T5 - T0) * (R0 + R5) / 2
    sh_all = (R5 - R0) * (T5 + T0) / 2
    assert abs((sc_all + sh_all) - (M5 - M0)) < D("0.000001")
    steps.append([
        "2020至2025累计",
        T5 - T0, G5 - G0, E5 - E0, S5 - S0, Dec5 - Dec0,
        M5 - M0, L5 - L0, Med5 - Med0, Non5 - Non0,
        q4((R5 - R0) * 100),
        q4(sc_all), q4(sh_all),
        q4((T5 - T0) * R0), q4((T5 - T0) * R5),
        "六年首尾累计变化与中点分解（注：2020年原文口径为中小微企业，2021年起为中小企业）"
    ])

    write_csv(
        "乙01实证",
        [
            "来源编号", "年度", "全国亿元", "货物亿元", "工程亿元", "服务亿元", "三项合计减全国亿元",
            "货物占比原文百分比", "工程占比原文百分比", "服务占比原文百分比",
            "政府集采亿元", "部门集采亿元", "分散采购亿元", "分散采购原文百分比",
            "公开招标原文百分比", "竞争性磋商原文百分比", "框架协议原文百分比",
            "中小含小微亿元", "小微亿元", "中小扣除小微亿元", "全国减中小亿元",
            "中小占全国复算百分比", "小微占全国复算百分比", "小微占中小复算百分比",
            "原文企业口径", "节能节水亿元", "环保产品亿元", "发布机构", "发布日", "原文定位", "网址"
        ],
        rows
    )

    write_csv(
        "乙01同比拆解",
        [
            "比较期", "全国增减亿元", "货物增减亿元", "工程增减亿元", "服务增减亿元", "分散采购增减亿元",
            "中小增减亿元", "小微增减亿元", "中小扣小微增减亿元", "全国减中小增减亿元",
            "中小占比增减百分点", "规模项亿元", "份额项亿元", "按前期份额规模项亿元", "按末期份额规模项亿元", "口径说明"
        ],
        steps
    )

    # 副表2：2025年度6家中央及地方预算单位决算政府采购支出与中小企业授予对照（全部来自官方决算PDF原件）
    dept_raw = [
        ("s", "国家统计局", "中央部门汇总", D("28140.75"), D("13745.37"), D("554.11"), D("13841.27"),
         D("8744.12"), D("31.1"), D("4398.91"), D("50.3"), D("18.9"), D("100.0"), D("53.6"),
         "2025年度部门决算第31页第六节政府采购支出说明",
         "https://www.stats.gov.cn/xxgk/cwxx/bmjs/202607/P020260724341908777098.pdf"),
        ("t", "国家医疗保障局", "中央部门汇总", D("10529.69"), D("1371.91"), D("0.00"), D("9157.78"),
         D("1645.81"), D("15.6"), D("810.90"), D("49.3"), D("53.2"), D("0.0"), D("10.0"),
         "2025年度部门决算第32页第九节政府采购支出说明（无工程类采购）",
         "https://www.nhsa.gov.cn/module/download/downfile.jsp?classid=0&filename=9b602bc4a3ea4d75ab364f6324ec1e09.pdf"),
        ("u", "国家信访局", "中央部门汇总", D("2424.95"), D("99.78"), D("375.03"), D("1950.15"),
         D("2405.76"), D("99.2"), D("2200.49"), D("91.5"), D("4.1"), D("0.0"), D("81.1"),
         "2025年度部门决算第26页第九节政府采购支出说明（原文未单列工程授予比例）",
         "https://www.gjxfj.gov.cn/20260723/16d15a33f6084b359aaa6e0d639bffc3/2026072316d15a33f6084b359aaa6e0d639bffc3_211bce84d886984f77b0e2bb723ef254d5.pdf"),
        ("v", "湖北省经济和信息化厅", "省级部门汇总", D("6239.93"), D("1276.74"), D("938.75"), D("4024.44"),
         D("3487.05"), D("55.9"), D("1849.01"), D("53.0"), D("84.3"), D("100.0"), D("68.1"),
         "2025年度部门决算第24页第十一节政府采购支出说明",
         "http://jxt.hubei.gov.cn/fbjd/xxgkml/czgk/czyjs/202609/P020260904675790990163.pdf"),
        ("w", "福建省应急管理厅", "省级部门汇总", D("5743.06"), D("18.10"), D("19.19"), D("5705.77"),
         D("5220.64"), D("90.90"), D("5186.08"), D("99.34"), D("100.0"), D("100.0"), D("90.84"),
         "2025年度部门决算第33至34页政府采购情况",
         "https://czt.fujian.gov.cn/ztzl/sjyjsgkpt/bmyjsgk/bmjs/2025nd/202609/P020260915668645093007.pdf"),
        ("x", "南方科技大学", "地方高校单位", D("28429.93"), D("13488.19"), D("6624.36"), D("8317.38"),
         D("12575.86"), D("44.2"), D("7119.16"), D("56.6"), D("42.5"), D("12.8"), D("72.1"),
         "2025年度部门决算第34至35页政府采购支出情况说明",
         "https://www.sz.gov.cn/attachment/1/1756/1756538/13028081.pdf"),
    ]
    dept_rows = []
    for (sid, name, lvl, tot, g, e, s, sme, p_sme_orig, mic, p_mic_orig, pg_sme, pe_sme, ps_sme, loc, url) in dept_raw:
        assert abs((g + e + s) - tot) <= D("0.02"), f"{name} 分项加总不等: {g+e+s} vs {tot}"
        srv_share = q2(s / tot * 100)
        sme_calc = q2(sme / tot * 100)
        mic_in_calc = q2(mic / sme * 100)
        dept_rows.append([
            sid, name, lvl, tot, g, e, s, srv_share,
            sme, p_sme_orig, sme_calc, mic, p_mic_orig, mic_in_calc,
            pg_sme, pe_sme, ps_sme, loc, url
        ])

    write_csv(
        "乙01部门决算对照",
        [
            "来源编号", "预算单位", "层级类型", "采购支出总额万元", "货物支出万元", "工程支出万元", "服务支出万元",
            "服务占总额复算百分比", "授予中小合同万元", "中小占总额原文百分比", "中小占总额复算百分比",
            "授予小微合同万元", "小微占中小原文百分比", "小微占中小复算百分比",
            "货物授中小原文百分比", "工程授中小原文百分比", "服务授中小原文百分比", "原文定位", "网址"
        ],
        dept_rows
    )

    print("乙01六年首尾:", steps[-1])
    print("乙01 2024->2025:", steps[-2])
    print("乙01 6部门决算服务占比与中小占比:", [(r[1], r[7], r[10], r[16]) for r in dept_rows])


def run_yi02():
    print("\n=== 复算 乙02：公共采购信息可达性与企业参与 ===")
    import os
    import sys

    cwd_bak = P.cwd()
    inv_dir = REF_BASE / "公开邀请"
    os.chdir(inv_dir)
    if str(inv_dir) not in sys.path:
        sys.path.insert(0, str(inv_dir))
    from 定样 import W, A
    os.chdir(cwd_bak)

    parse_dt = dt.datetime.fromisoformat
    base_rows = []
    fee_rows = []
    all_40 = []

    for x in W:
        if x["pair"] != "直列":
            continue
        d_pub = parse_dt(x["pub"])
        d_enr = parse_dt(x["enrol"])
        d_sub = parse_dt(x["submit"])
        is_fee = x["id"] in ("C3D5DEC", "C5839B3")
        assert is_fee == ("缴费截止时间" in x["txt"][x["e1"] - 18:x["e1"]])
        assert d_pub <= d_enr <= d_sub

        txt = x["txt"]
        title_clean = x["title"].replace("\n", " ").strip()
        if "竞争性磋商" in title_clean or "磋商" in txt[:600]:
            method = "竞争性磋商"
        elif "竞争性谈判" in title_clean or "谈判" in txt[:600]:
            method = "竞争性谈判"
        elif "公开招标" in title_clean or "招标公告" in title_clean or "招标文件" in txt[:600]:
            method = "公开招标"
        else:
            method = "其他采购"

        e_ctx = txt[max(0, x["e1"] - 60):min(len(txt), x["e2"] + 160)]
        if re.search(r"政采云|电子交易|电子招标|木典|CA数字证书|zbzx\.mnnu", e_ctx) or x["host"] in ("zbzx.mnnu.edu.cn", "ztb.hubu.edu.cn"):
            channel = "电子平台"
        elif re.search(r"邮箱|邮件", e_ctx):
            channel = "邮件登记"
        elif re.search(r"现场|携带以下资料|携带如下资料", e_ctx):
            channel = "现场或线下"
        else:
            channel = "代理机构登记"

        enr_win_min = int((d_enr - d_pub).total_seconds() / 60)
        gap_min = int((d_sub - d_enr).total_seconds() / 60)
        total_min = int((d_sub - d_pub).total_seconds() / 60)

        row = [
            x["id"], "首轮直列主表" if not is_fee else "首轮缴费对照",
            x["region"], x["host"], title_clean, method, channel,
            x["pub"], x["enrol"], x["submit"],
            "缴费截止" if is_fee else "购标或获取文件",
            enr_win_min, gap_min, total_min,
            x["url"],
            "原始邀请明列截止时点；24:00统一转为次日00:00，不含个人联系方式，未追踪后续更正"
        ]
        all_40.append(row)
        if is_fee:
            fee_rows.append(row)
        else:
            base_rows.append(row)

    assert (len(A), len(W), len(all_40), len(base_rows), len(fee_rows)) == (515, 171, 40, 38, 2)

    # 独立扩充跨省跨平台新核实明列双时点公开公告样本（12条，覆盖9个省级地区及央行集采，无任何个人手机号）
    new_verified_raw = [
        ("N2601BJ", "北京", "www.bjsjs.gov.cn", "北京市石景山区2027年背街小巷精细化保洁服务项目竞争性磋商公告",
         "竞争性磋商", "电子平台", "2026-11-24", "2026-11-30 17:00", "2026-12-07 09:00",
         "https://www.bjsjs.gov.cn/sjsggzy/jyxxzccg/7404.jhtml"),
        ("N2602BJ", "北京", "kw.beijing.gov.cn", "北京市科学技术委员会2026年政府法律顾问服务竞争性磋商公告",
         "竞争性磋商", "电子平台", "2026-06-12", "2026-06-22 17:00", "2026-06-24 14:00",
         "https://kw.beijing.gov.cn/zwgk/zfxxgk/fdzdgknr/zfcg/202606/t20260615_4700711.html"),
        ("N2603BJ", "北京", "www.bjsjs.gov.cn", "北京市石景山医院污水站运维服务项目公开招标公告",
         "公开招标", "电子平台", "2026-05-18", "2026-05-26 17:00", "2026-06-10 09:30",
         "https://www.bjsjs.gov.cn/sjsggzy/jyxxzccg/7091.jhtml"),
        ("N2604GD", "广东", "dgamr.dg.gov.cn", "东莞市市场监督管理局2026年优势支柱型产业重点产业链质量提升项目竞争性磋商公告",
         "竞争性磋商", "现场或线下", "2026-05-13", "2026-05-20 17:30", "2026-05-26 10:00",
         "http://dgamr.dg.gov.cn/qtxxgk/cggs/content/post_4540083.html"),
        ("N2605GD", "广东", "jtj.gz.gov.cn", "广州市交通运输局交通规划发展咨询服务竞争性磋商公告",
         "竞争性磋商", "邮件登记", "2026-09-24", "2026-10-09 17:30", "2026-10-10 14:30",
         "https://jtj.gz.gov.cn/gkmlpt/content/11/11021/post_11021487.html"),
        ("N2606GD", "广东", "www.hengqin.gov.cn", "横琴粤澳深度合作区统计局2026年通讯运营商大数据服务竞争性磋商公告",
         "竞争性磋商", "电子平台", "2026-05-28", "2026-06-04 17:30", "2026-06-09 15:00",
         "https://www.hengqin.gov.cn/drs/zwgk/xxgk/tzgg/content/post_3910037.html"),
        ("N2607SC", "四川", "www.scjg.gov.cn", "2026年第十六届中国航空航天博览会四川展团参展宣传视频项目竞争性磋商采购公告",
         "竞争性磋商", "邮件登记", "2026-11-02", "2026-11-06 17:00", "2026-11-10 10:00",
         "https://www.scjg.gov.cn/news/5678.html"),
        ("N2608SX", "陕西", "ftp.ccgp.gov.cn", "吴堡县水利局岔上镇宋家条村拐沟等28座病险淤地坝除险加固工程竞争性磋商公告",
         "竞争性磋商", "电子平台", "2026-12-17", "2026-12-24 18:00", "2026-12-28 13:30",
         "http://ftp.ccgp.gov.cn/cggg/dfgg/jzxcs/202612/t20261217_27900443.htm"),
        ("N2609AH", "安徽", "dohurd.ah.gov.cn", "安徽省住房和城乡建设厅2026年安徽省黄山杯奖现场复核项目磋商公告",
         "竞争性磋商", "电子平台", "2026-04-28", "2026-05-08 23:59", "2026-05-09 14:30",
         "https://dohurd.ah.gov.cn/public/6991/58220241.html"),
        ("N2610JL", "吉林", "www.jl.gov.cn", "白山市浑江区人民法院采购安保服务项目（二次）竞争性磋商公告",
         "竞争性磋商", "电子平台", "2026-12-04", "2026-12-11 17:00", "2026-12-17 13:00",
         "http://www.jl.gov.cn/ggzy/zfcg/cggg/202612/t20261204_9756274.html"),
        ("N2611SH", "上海", "jzcg.pbc.gov.cn", "中国银联2026年第三批PC服务器采购项目（包5）公开招标公告",
         "公开招标", "电子平台", "2026-11-24", "2026-12-01 17:00", "2026-12-15 09:30",
         "https://jzcg.pbc.gov.cn/freecms/site/rmyh/ggxx/info/2026/858df8ecd996438a9a145296710d2f12.html"),
        ("N2612JS", "江苏", "hbj.lyg.gov.cn", "连云港市灌云生态环境局2026年大气环境质量精准管控服务项目竞争性磋商公告",
         "竞争性磋商", "电子平台", "2026-08-28", "2026-09-04 23:59", "2026-09-08 10:00",
         "http://hbj.lyg.gov.cn/lygshbj/zfcg/content/c25fb469-014d-435f-a0d4-76f82ef8668c.html"),
    ]
    exp_rows = []
    seen_urls = {r[14] for r in all_40}
    for (nid, reg, host, title, method, ch, pub, enr, sub, url) in new_verified_raw:
        assert url not in seen_urls, f"重复URL: {url}"
        seen_urls.add(url)
        dp, de, ds = parse_dt(pub), parse_dt(enr), parse_dt(sub)
        assert dp <= de <= ds
        exp_rows.append([
            nid, "跨省扩充核实组", reg, host, title, method, ch,
            pub, enr, sub, "购标或获取文件",
            int((de - dp).total_seconds() / 60),
            int((ds - de).total_seconds() / 60),
            int((ds - dp).total_seconds() / 60),
            url,
            "跨省政府网与公资平台新增核实样本；下午时点统一按24小时制归一化，剔除一切个人联系方式"
        ])

    headers_main = [
        "公告编号", "样本分组", "站点地区", "来源域名", "题名", "采购方式", "获取渠道",
        "公告日", "第一截止时间", "递交截止时间", "第一时点含义",
        "公告至第一截止分钟", "两截止相隔分钟", "公告至递交总分钟", "网址", "定位口径"
    ]
    # 主表保存首轮38条，独立扩充表保存新增12条，严防混用分母，同时在回放表中分别报告38条、12条与50条合并参考列
    write_csv("乙02实证", headers_main, base_rows)
    write_csv("乙02跨省扩充核实", headers_main, exp_rows)
    write_csv("乙02缴费对照", headers_main, fee_rows)

    filter_rows = (
        [["首轮候选总数", len(A)]]
        + [[f"排除·{k}", v] for k, v in collections.Counter(x["why"] for x in A if x["why"]).items()]
        + [["首轮筛选保留", len(W)]]
        + [[f"分支·{k or '无第一时点'}", v] for k, v in collections.Counter(x["pair"] for x in W).items()]
        + [["直列剔除缴费对照", len(fee_rows)],
           ["首轮直列主表", len(base_rows)],
           ["独立跨省扩充核实组", len(exp_rows)]]
    )
    write_csv("乙02筛选过程", ["阶段", "数量"], filter_rows)

    def replay_group(rs, label):
        for j in [1, 2, 3, 5, 7, 10, 14]:
            pts = [(parse_dt(r[7]) + dt.timedelta(days=j, hours=9), parse_dt(r[8]), parse_dt(r[9])) for r in rs]
            elig = sum(u < v for u, _, v in pts)
            exp = sum(t < u < v for u, t, v in pts)
            eq = sum(t == u < v for u, t, v in pts)
            both_ok = elig - exp - eq
            pct = q2(D(exp * 100) / D(elig)) if elig else ""
            yield [
                label, j, len(rs), elig, exp, eq, both_ok, pct,
                "以公告日00:00为第零日，在当地第N个自然日09:00检查；不推断具体发稿时刻，不计节假日与后续更正"
            ]

    hosts_38 = collections.Counter(r[3] for r in base_rows)
    combined_50 = base_rows + exp_rows
    groups = [
        (base_rows, "首轮主表38条"),
        (all_40, "首轮含缴费40条"),
        ([r for r in base_rows if "(二次)" not in r[4] and "第二次" not in r[4]], "首轮去二次33条"),
        (exp_rows, "跨省扩充组12条"),
        (combined_50, "两组合并观察50条"),
    ] + [([r for r in base_rows if r[3] != h], f"首轮剔除{h}") for h in hosts_38]

    replay_out = [row for rs, lbl in groups for row in replay_group(rs, lbl)]
    write_csv(
        "乙02发现时点回放",
        ["组别", "公告后自然日", "组内条数", "尚未到递交截止", "已过第一时点仍未到递交截止",
         "恰逢第一时点且未到递交截止", "两项均未到截止", "已过第一时点占未到递交百分比", "回放假设"],
        replay_out
    )

    gaps_38 = sorted(r[12] for r in base_rows)
    gaps_12 = sorted(r[12] for r in exp_rows)
    gaps_50 = sorted(r[12] for r in combined_50)
    enr_38 = sorted(r[11] for r in base_rows)
    enr_12 = sorted(r[11] for r in exp_rows)
    print("首轮38条两截止间隔中位数(分钟/天):", statistics.median(gaps_38), round(statistics.median(gaps_38)/1440, 2))
    print("扩充12条两截止间隔中位数(分钟/天):", statistics.median(gaps_12), round(statistics.median(gaps_12)/1440, 2))
    print("合并50条两截止间隔中位数(分钟/天):", statistics.median(gaps_50), round(statistics.median(gaps_50)/1440, 2))
    print("首轮38条获取窗口中位数(分钟/天):", statistics.median(enr_38), round(statistics.median(enr_38)/1440, 2))
    print("扩充12条获取窗口中位数(分钟/天):", statistics.median(enr_12), round(statistics.median(enr_12)/1440, 2))
    for r in replay_out:
        if r[0] in ("首轮主表38条", "跨省扩充组12条", "两组合并观察50条") and r[1] in (3, 5, 7, 10, 14):
            print("  回放:", r[:8])
    lo7 = [r[7] for r in replay_out if r[0].startswith("首轮剔除") and r[1] == 7]
    print("首轮第7天逐站剔除区间:", min(lo7), "~", max(lo7))


def run_yi06():
    print("\n=== 复算 乙06：企业获客与公开商机检索 ===")
    # 严格排除乙02已用样本网址，从首筛合格初始邀请池按域名分层抽取14省市17站点共117篇真实公告构建独立检索语料库
    yi02_used = set()
    for fn in ("乙02实证.csv", "乙02跨省扩充核实.csv", "乙02缴费对照.csv"):
        p = OUT_DIR / fn
        if p.is_file():
            for row in csv.reader(p.open(encoding="utf-8-sig")):
                for cell in row:
                    if cell.startswith("http"):
                        yi02_used.add(cell.strip())
    p_src2 = OUT_DIR / "乙02来源.txt"
    if p_src2.is_file():
        for line in p_src2.read_text(encoding="utf-8").splitlines():
            if "|" in line:
                yi02_used.add(line.split("|")[5].strip())

    raw_pool = json.loads((REF_BASE / "公开邀请/审核/首筛.json").read_text(encoding="utf-8"))
    clean_pool = [x for x in raw_pool if not x["why"] and x["url"] not in yi02_used and len(x["txt"]) >= 1200]

    by_host = collections.defaultdict(list)
    for x in sorted(clean_pool, key=lambda r: r["uid"]):
        if len(by_host[x["host"]]) < 9:
            by_host[x["host"]].append(x)
    corpus = [x for h in sorted(by_host) for x in by_host[h]]
    assert len(corpus) == 117 and len(by_host) == 17 and len(set(x["region"] for x in corpus)) == 14

    def clip_nav(b):
        return re.split(r"上一[页条篇则][:：]?|下一[条篇则][:：]?|推荐阅读|相关公告如下|友情链接|点击返回列表|最新新闻|热点新闻", b)[0]

    def demand_zone(x):
        cb = clip_nav(x["txt"])
        m = re.search(r"(?:项目概况|一、项目基本情况|一、项目名称|一、招标条件|1[、.]项目编号|采购内容及要求)", cb)
        s = cb[m.start():] if m else cb
        s = re.split(r"(?:★?(?:二|五|六)、(?:申请人|供应商|投标人|报价人)的?资格|(?:二|五|六)、资格条件|2[、.]供应商资格|投标过程中遇到软件|电子签章已更换|工程审计结束后)", s)[0]
        return x["title"] + " " + s

    # 保存117篇语料明细副表（剔除一切个人手机号隐私，仅公布结构长度与原始链接）
    corpus_rows = []
    for idx, x in enumerate(corpus, 1):
        doc_id = f"D{idx:03d}"
        t_clean = x["title"].replace("\n", " ").strip()
        dz = demand_zone(x)
        corpus_rows.append([
            doc_id, x["region"], x["host"], x["pub"], t_clean,
            len(t_clean), len(x["txt"]), len(dz),
            q2(D(len(dz) * 100) / D(len(x["txt"]))),
            x["url"],
            "14省市17站点分层独立语料；需求区指项目概况与采购需求段，剥离资格模板、页脚导航与CA说明"
        ])
    write_csv(
        "乙06语料样本",
        ["语料编号", "站点地区", "来源域名", "发布日", "公告标题",
         "标题字符数", "全页字符数", "需求区字符数", "需求区占全页百分比", "网址", "抽取口径"],
        corpus_rows
    )

    # 16组企业真实检索词实验（A组10项专精工艺/产品词，B组6项高频公文碰撞词）
    queries = [
        ("Q01", "A组·专精工艺与产品词", "液相色谱与质谱仪器商", "色谱", "仪器设备", lambda x: "色谱" in demand_zone(x)),
        ("Q02", "A组·专精工艺与产品词", "科研与工业激光器厂商", "激光", "设备更新", lambda x: "激光" in demand_zone(x)),
        ("Q03", "A组·专精工艺与产品词", "三维扫描与增材制造厂", "3D", "实训设备", lambda x: "3D" in demand_zone(x)),
        ("Q04", "A组·专精工艺与产品词", "虚拟拍摄与演播系统商", "XR", "实验实训", lambda x: "XR" in demand_zone(x)),
        ("Q05", "A组·专精工艺与产品词", "红外相机与光谱设备商", "红外", "进口设备", lambda x: "红外" in demand_zone(x)),
        ("Q06", "A组·专精工艺与产品词", "国产基础软件与系统商", "操作系统", "信创", lambda x: "操作系统" in demand_zone(x)),
        ("Q07", "A组·专精工艺与产品词", "物理隔振与手套箱厂商", "手套箱", "平台条件", lambda x: "手套箱" in demand_zone(x)),
        ("Q08", "A组·专精工艺与产品词", "智慧教室中控系统厂商", "中控系统", "配套设备", lambda x: "中控系统" in demand_zone(x)),
        ("Q09", "A组·专精工艺与产品词", "网点终端安全防插拔厂", "防插拔", "智能化设备", lambda x: "防插拔" in demand_zone(x)),
        ("Q10", "A组·专精工艺与产品词", "导视招牌与发光字厂商", "发光字", "文化建设", lambda x: "发光字" in demand_zone(x)),
        ("Q11", "B组·高频公文碰撞词", "管理软件与平台开发商", "软件", "管理平台",
         lambda x: any(k in x["title"] for k in ("软件", "平台", "系统", "数据", "模块", "信创")) and "软件" in demand_zone(x)),
        ("Q12", "B组·高频公文碰撞词", "会计师与工程造价审计所", "审计", "咨询服务", lambda x: "审计" in x["title"]),
        ("Q13", "B组·高频公文碰撞词", "电梯销售与特种维保商", "电梯", "更新项目",
         lambda x: "电梯" in x["title"] or "电梯采购" in demand_zone(x) or "电梯更新" in demand_zone(x)),
        ("Q14", "B组·高频公文碰撞词", "消防维保与报警工程商", "消防", "维保服务",
         lambda x: "消防" in x["title"] or "火灾自动报警" in x["title"]),
        ("Q15", "B组·高频公文碰撞词", "第三方工程与特种检测所", "检测", "技术服务", lambda x: "检测" in x["title"]),
        ("Q16", "B组·高频公文碰撞词", "节能环保与绿色设备商", "节能", "改造项目", lambda x: "机电设备" in x["title"]),
    ]

    exp_rows = []
    tot_gt = tot_t_hit = tot_t_tp = tot_raw_hit = tot_raw_tp = tot_dem_hit = tot_dem_tp = 0
    tot_raw_chars = tot_dem_chars = 0

    for qid, grp, persona, kw, admin_kw, gt_fn in queries:
        gt_set = {i for i, x in enumerate(corpus) if gt_fn(x)}
        t_hits = [i for i, x in enumerate(corpus) if kw in x["title"]]
        raw_hits = [i for i, x in enumerate(corpus) if kw in x["txt"]]
        dem_hits = [i for i, x in enumerate(corpus) if kw in demand_zone(x)]
        admin_t_hits = [i for i, x in enumerate(corpus) if admin_kw in x["title"]]

        # 布尔匹配下所有命中项得分并列为1；词频排序下统计同一词频的最大同分并列簇规模
        tf_counter = collections.Counter(corpus[i]["txt"].count(kw) for i in raw_hits)
        max_tf_tie = max(tf_counter.values()) if tf_counter else 0

        t_tp = len(set(t_hits) & gt_set)
        raw_tp = len(set(raw_hits) & gt_set)
        dem_tp = len(set(dem_hits) & gt_set)
        raw_noise = len(raw_hits) - raw_tp
        dem_noise = len(dem_hits) - dem_tp

        raw_chars = sum(len(corpus[i]["txt"]) for i in raw_hits)
        dem_chars = sum(len(demand_zone(corpus[i])) for i in dem_hits)

        tot_gt += len(gt_set)
        tot_t_hit += len(t_hits); tot_t_tp += t_tp
        tot_raw_hit += len(raw_hits); tot_raw_tp += raw_tp
        tot_dem_hit += len(dem_hits); tot_dem_tp += dem_tp
        tot_raw_chars += raw_chars; tot_dem_chars += dem_chars

        sample_url = corpus[dem_hits[0]]["url"] if dem_hits else (corpus[raw_hits[0]]["url"] if raw_hits else corpus[0]["url"])
        exp_rows.append([
            qid, grp, persona, kw, admin_kw, len(gt_set),
            len(t_hits), t_tp,
            len(raw_hits), raw_tp, raw_noise,
            len(raw_hits), max_tf_tie,
            len(dem_hits), dem_tp, dem_noise,
            len(admin_t_hits),
            raw_chars, dem_chars,
            q2(D(raw_chars) / D("450")), q2(D(dem_chars) / D("450")),
            sample_url,
            "基于乙06语料样本117篇实测；布尔并列数为全页布尔同分条数，词频最大并列簇为相同出现次数最多文档数；阅读耗时按每分钟450字符折算"
        ])

    write_csv(
        "乙06实证",
        [
            "实验编号", "词组分组", "供应商画像", "供应商检索词", "对应买方公文词", "真实相关篇数",
            "仅搜标题命中数", "仅搜标题真相关数",
            "全页粗搜命中数", "全页粗搜真相关数", "全页粗搜噪音数",
            "布尔同分并列篇数", "词频排序最大并列簇",
            "需求区精洗命中数", "需求区精洗真相关数", "需求区精洗噪音数",
            "公文词标题命中数",
            "全页粗搜审阅字符数", "需求区精洗审阅字符数",
            "全页粗搜折算分钟", "需求区精洗折算分钟",
            "代表性命中原件网址", "统计口径"
        ],
        exp_rows
    )

    # 副表2：六类高频公文噪音来源部位拆解
    noise_breakdown = []
    for qid, kw, note in [
        ("Q15", "检测", "法定回避条款（为项目提供整体设计规范编制监理检测等服务不得再参加）及关联链接"),
        ("Q16", "节能", "政府采购政策例行声明（强制采购优先采购节能产品环境标志产品）"),
        ("Q12", "审计", "资格审查近三年财务审计报告要求、工程竣工审计结算条款与页脚邻近链接"),
        ("Q11", "软件", "电子投标制作工具软件技术支持说明及电子签章软件服务商固定提示"),
        ("Q14", "消防", "综合建筑工程背景概况描述及页脚其他公告导航"),
        ("Q13", "电梯", "代理机构办公地址乘车乘电梯指引（如某银行旁电梯上六楼）及上下篇推荐链接"),
    ]:
        row = next(r for r in exp_rows if r[0] == qid)
        noise_breakdown.append([
            qid, kw, row[5], row[8], row[10], row[12], row[13], row[15],
            q2(D((row[10] - row[15]) * 100) / D(row[10])) if row[10] else 0.0,
            note, row[21]
        ])
    write_csv(
        "乙06噪音部位拆解",
        ["实验编号", "检索词", "真实相关数", "全页命中数", "全页噪音数", "词频最大并列簇",
         "需求区命中数", "需求区残余噪音", "结构清洗滤噪率百分比", "主要噪音寄生部位", "代表原件网址"],
        noise_breakdown
    )

    print(f"乙06 语料库: 14省17站 {len(corpus)} 篇, 全页总字数 {sum(r[6] for r in corpus_rows)}, 需求区占 {q2(D(sum(r[7] for r in corpus_rows)*100)/D(sum(r[6] for r in corpus_rows)))}%")
    portal_groups = [
        ("地方公资与政采网", [r for r in corpus_rows if r[2] == "ggzy.lyg.gov.cn"]),
        ("高校采招门户", [r for r in corpus_rows if "edu.cn" in r[2]]),
        ("商业银行集采门户", [r for r in corpus_rows if r[2] == "pms2g.shrcb.com"]),
        ("三甲医院门户", [r for r in corpus_rows if r[2] == "gxyyfy.cn"]),
    ]
    for pname, plst in portal_groups:
        p_raw = sum(r[6] for r in plst)
        p_dem = sum(r[7] for r in plst)
        p_tavg = q2(D(sum(r[5] for r in plst)) / D(len(plst)))
        print(f"  门户分面[{pname}]: {len(plst)}篇, 标题均长={p_tavg}字, 全页均长={round(p_raw/len(plst),1)}字, 需求区占比={q2(D(p_dem*100)/D(p_raw))}%")
    print(f"乙06 16组汇总: 真相关={tot_gt}, 仅标题={tot_t_tp}/{tot_t_hit} (召回 {q2(D(tot_t_tp*100)/D(tot_gt))}%), "
          f"全页粗搜={tot_raw_tp}/{tot_raw_hit} (准确 {q2(D(tot_raw_tp*100)/D(tot_raw_hit))}%, 噪音 {tot_raw_hit-tot_raw_tp}, 读字 {tot_raw_chars}, {q2(D(tot_raw_chars)/D(450))}分钟), "
          f"需求区精洗={tot_dem_tp}/{tot_dem_hit} (准确 {q2(D(tot_dem_tp*100)/D(tot_dem_hit))}%, 噪音 {tot_dem_hit-tot_dem_tp}, 读字 {tot_dem_chars}, {q2(D(tot_dem_chars)/D(450))}分钟)")


if __name__ == "__main__":
    run_yi01()
    run_yi02()
    run_yi06()
