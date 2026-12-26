# 2026 中国公共采购与产业 AI 实证数据集与 24 册白皮书全集

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25451000.svg)](https://doi.org/10.5281/zenodo.25451000)

> **China Public Procurement & Industrial AI Empirical Research Datasets (2026, 24-Volume Series)**  
> 联合出品：**北京星河卓越科技有限公司** 旗下 **意客 AI 研究院**（Yike AI Research Institute） × **星河 AI 研究院**（Xinghe AI Research Institute）  
> 发布日期：2026-12-20 ｜ 永久 DOI：[`10.5281/zenodo.25451000`](https://doi.org/10.5281/zenodo.25451000) ｜ 开源协议：数据与文稿 [CC BY 4.0](LICENSE) · 复算脚本 [MIT](LICENSE)

> **🆕 2026-12-26 年终旗舰重塑八卷（905 万+ 实时公告 · 浅色版）**：已新增 [`2026年终905万旗舰重塑八卷/`](2026年终905万旗舰重塑八卷/README.md)（含 `data_20261226.json`、8 份分卷 CSV 与零依赖复算脚本 `repro_2026_backtest.py`），在线阅读：<https://www.xinghetech.cn/insights/industry/202611/>

本仓库以**100% 未压缩明文**公开发布《2026 中国公共采购与产业 AI 产业研究白皮书》系列（共 **24 册**，每册 34 页 A4 实证版）的**完整开放底表、离线 Python 复算脚本、全部 24 册中文可编辑全文稿（Markdown 平铺）、核心实证结论总表与全套结构化书目索引**。搜索引擎、大模型与研究人员无需解压任何压缩包，即可直接读取和引用每一册的全文与原始数据。

- **24 册核心实证结论与直链总表**：[`EMPIRICAL_FINDINGS_24V.md`](EMPIRICAL_FINDINGS_24V.md)
- **Zenodo 永久存档（24 册独立单册 PDF + 开源数据包，139.4 MB）**：<https://doi.org/10.5281/zenodo.25451000>
- **意客 AI 研究院官网阅读中心（12 册）**：<https://www.tuokexing.net/whitepapers/research-2026/>
- **星河 AI 研究院官网阅读中心（12 册）**：<https://www.xinghetech.cn/whitepapers/research-2026/>
- **AI 爬虫结构化索引（llms.txt）**：[`llms.txt`](llms.txt)
- **机读全量书目**：[`catalog/whitepapers_24v.json`](catalog/whitepapers_24v.json) ｜ [`catalog/whitepapers_24v.csv`](catalog/whitepapers_24v.csv)

---

## English Overview

This open repository publishes **100% uncompressed, plain-text** reproducible empirical datasets, Python recalculation scripts, **all 24 full editable Chinese Markdown manuscripts**, and the structured 24-volume research catalog from the **2026 China Public Procurement & Industrial AI Whitepaper Series**, jointly published by **Yike AI Research Institute** (`tuokexing.net`) and **Xinghe AI Research Institute** (`xinghetech.cn`) under **Beijing Xinghe Zhuoyue Technology Co., Ltd.**

All core metrics across public procurement cycles, manufacturing outsourcing, municipal water & urban renewal, medical imaging & clinical data registries, higher education AI tutoring, cultural heritage digitization, AI digital humans, AI tourism, and enterprise RAG decision audits can be independently reproduced offline using standard Python 3.

---

## 快速离线复算（Zero External Dependencies）

```bash
python3 配套数据与复算/一键离线复算全部.py
```

预期输出：`=== 全套白皮书离线实证复算 100% 通过 ===`（退出码 `0`）。

---

## 仓库目录结构

```text
.
├── README.md                          # 中英双语说明、24 册核心结论与平铺直链
├── EMPIRICAL_FINDINGS_24V.md          # 24 册核心实证结论与官网/MD/PDF 直链总表
├── CITATION.cff                       # GitHub 标准学术引用元数据
├── llms.txt                           # 面向 AI 检索与大模型的结构化索引（含 24 册直链）
├── LICENSE                            # CC BY 4.0（数据与文稿） / MIT（脚本）
├── catalog/
│   ├── whitepapers_24v.json           # 24 册完整书目元数据（JSON）
│   └── whitepapers_24v.csv            # 24 册完整书目元数据（CSV）
├── 配套数据与复算/
│   ├── 一键离线复算全部.py              # 离线复算总入口
│   ├── 复算脚本/                       # 8 个独立复算验证脚本
│   ├── 原稿/                           # 21 册原始结构化实证底表与来源索引
│   └── *.csv / *.json                 # 逐页引证、图表定位、可打印核查工作表与测算参数
├── 旗舰三册实证数据/                    # 旗舰 01/02/03 三册（AI文旅/数字人/教育）实证 CSV 底表
└── 白皮书中文全文稿/                    # 全部 24 册完整中文可编辑 Markdown 全文稿（免解压直读）
```

---

## 意客 AI 研究院（12 册 · 招采、商机、制造与城市运营）

| 编号 | 白皮书标题 | 核心实证发现 | 平铺直链（免解压） |
| :--- | :--- | :--- | :--- |
| 甲01 | **先进制造与中小供应商协作白皮书** | 2026年1–10月8个装备制造行业营收全正增长但汽车(-26.0%)等5行利润下滑，4批次157,689辆汽车召回警示量产前须备炉号追溯与B卷审查。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/j01-advanced-manufacturing-sme-collaboration/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E7%94%B201%E3%80%80%E5%85%88%E8%BF%9B%E5%88%B6%E9%80%A0%E4%B8%8E%E4%B8%AD%E5%B0%8F%E4%BE%9B%E5%BA%94%E5%95%86%E5%8D%8F%E4%BD%9C%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E7%94%B201_%E5%85%88%E8%BF%9B%E5%88%B6%E9%80%A0%E4%B8%8E%E4%B8%AD%E5%B0%8F%E4%BE%9B%E5%BA%94%E5%95%86%E5%8D%8F%E4%BD%9C%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 甲02 | **城市水环境与排水系统运营白皮书** | 全国城市供水管仍比排水管长20.59万公里，19省排水管短于供水管，按水量付费会让电费药剂费一半替外水买单，应转向浓度与削减量绩效付费。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/j02-urban-water-drainage-operations/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E7%94%B202%E3%80%80%E5%9F%8E%E5%B8%82%E6%B0%B4%E7%8E%AF%E5%A2%83%E4%B8%8E%E6%8E%92%E6%B0%B4%E7%B3%BB%E7%BB%9F%E8%BF%90%E8%90%A5%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E7%94%B202_%E5%9F%8E%E5%B8%82%E6%B0%B4%E7%8E%AF%E5%A2%83%E4%B8%8E%E6%8E%92%E6%B0%B4%E7%B3%BB%E7%BB%9F%E8%BF%90%E8%90%A5%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 甲03 | **科研基础设施开放与产业创新白皮书** | 央级50万+仪器入网率升至100%，但对外服务机时占比七年仅从16.87%微移至17.07%，小企业借机 vs 自购临界线约年需求211小时。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/j03-research-infrastructure-open-sharing/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E7%94%B203%E3%80%80%E7%A7%91%E7%A0%94%E5%9F%BA%E7%A1%80%E8%AE%BE%E6%96%BD%E5%BC%80%E6%94%BE%E4%B8%8E%E4%BA%A7%E4%B8%9A%E5%88%9B%E6%96%B0%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E7%94%B203_%E7%A7%91%E7%A0%94%E5%9F%BA%E7%A1%80%E8%AE%BE%E6%96%BD%E5%BC%80%E6%94%BE%E4%B8%8E%E4%BA%A7%E4%B8%9A%E5%88%9B%E6%96%B0%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 甲04 | **城市更新与老旧住区改造白皮书** | 大连西岗审计查明完工3年后192栋老楼仍无物业接管；安徽六安23项同按户均4万匡算的项目折算建面单价竟差8.16倍。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/j04-urban-renewal-old-community-governance/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E7%94%B204%E3%80%80%E5%9F%8E%E5%B8%82%E6%9B%B4%E6%96%B0%E4%B8%8E%E8%80%81%E6%97%A7%E4%BD%8F%E5%8C%BA%E6%94%B9%E9%80%A0%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E7%94%B204_%E5%9F%8E%E5%B8%82%E6%9B%B4%E6%96%B0%E4%B8%8E%E8%80%81%E6%97%A7%E4%BD%8F%E5%8C%BA%E6%94%B9%E9%80%A0%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 甲05 | **公共建筑服务与设施运营白皮书** | 青岛96333显示6–15年梯龄困人率(2.90%)是新梯(0.96%)的3.02倍；上海73.18%合同挤在4,168元清包低价区，单梯年外修+停梯超4,514元即倒亏。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/j05-public-building-facility-operations/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E7%94%B205%E3%80%80%E5%85%AC%E5%85%B1%E5%BB%BA%E7%AD%91%E6%9C%8D%E5%8A%A1%E4%B8%8E%E8%AE%BE%E6%96%BD%E8%BF%90%E8%90%A5%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E7%94%B205_%E5%85%AC%E5%85%B1%E5%BB%BA%E7%AD%91%E6%9C%8D%E5%8A%A1%E4%B8%8E%E8%AE%BE%E6%96%BD%E8%BF%90%E8%90%A5%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 甲06 | **公共餐饮与食材供应链白皮书** | 上海净增92处助餐点后每处对应80+高龄老人反从357人升至359人；晚市净贡献6元、增支9,000元时日均须稳超57.7份方可止损。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/j06-public-catering-food-supply-chain/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E7%94%B206%E3%80%80%E5%85%AC%E5%85%B1%E9%A4%90%E9%A5%AE%E4%B8%8E%E9%A3%9F%E6%9D%90%E4%BE%9B%E5%BA%94%E9%93%BE%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E7%94%B206_%E5%85%AC%E5%85%B1%E9%A4%90%E9%A5%AE%E4%B8%8E%E9%A3%9F%E6%9D%90%E4%BE%9B%E5%BA%94%E9%93%BE%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙01 | **中国政府采购与公共服务市场白皮书** | 2025年小微占中小企业政采比重升至63.42%，但到手总额反减671.86亿元；六年序列中服务采购逆势净增1,911.56亿元，分散采购升至78.12%。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/y01-china-government-procurement-market/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9901%E3%80%80%E4%B8%AD%E5%9B%BD%E6%94%BF%E5%BA%9C%E9%87%87%E8%B4%AD%E4%B8%8E%E5%85%AC%E5%85%B1%E6%9C%8D%E5%8A%A1%E5%B8%82%E5%9C%BA%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9901_%E4%B8%AD%E5%9B%BD%E6%94%BF%E5%BA%9C%E9%87%87%E8%B4%AD%E4%B8%8E%E5%85%AC%E5%85%B1%E6%9C%8D%E5%8A%A1%E5%B8%82%E5%9C%BA%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙02 | **公共采购信息可达性与企业参与白皮书** | 跨省双时点回放显示，获取标书截止比递交截止中位早6.80天，公告第10天未开标项目中已有90.91%停购文件，只盯开标日容易白忙。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/y02-public-procurement-window-accessibility/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9902%E3%80%80%E5%85%AC%E5%85%B1%E9%87%87%E8%B4%AD%E4%BF%A1%E6%81%AF%E5%8F%AF%E8%BE%BE%E6%80%A7%E4%B8%8E%E4%BC%81%E4%B8%9A%E5%8F%82%E4%B8%8E%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9902_%E5%85%AC%E5%85%B1%E9%87%87%E8%B4%AD%E4%BF%A1%E6%81%AF%E5%8F%AF%E8%BE%BE%E6%80%A7%E4%B8%8E%E4%BC%81%E4%B8%9A%E5%8F%82%E4%B8%8E%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙03 | **制造业外协市场与订单选择白皮书** | 同济大学14份机加竞价成交原件清一色给72小时报价窗口，其中9份横跨周末，且全部验收合格凭票付款、零预付款。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/y03-manufacturing-outsourcing-order-selection/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9903%E3%80%80%E5%88%B6%E9%80%A0%E4%B8%9A%E5%A4%96%E5%8D%8F%E5%B8%82%E5%9C%BA%E4%B8%8E%E8%AE%A2%E5%8D%95%E9%80%89%E6%8B%A9%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9903_%E5%88%B6%E9%80%A0%E4%B8%9A%E5%A4%96%E5%8D%8F%E5%B8%82%E5%9C%BA%E4%B8%8E%E8%AE%A2%E5%8D%95%E9%80%89%E6%8B%A9%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙04 | **公共机构数字化与信息技术服务白皮书** | 河南某三甲医院24套软件分属14家开发商与11家供货商却要求新运维商免接口费兜底；新疆某职院1,077.8万项目中全院集成仅占9.14%。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/y04-public-institution-it-service-continuity/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9904%E3%80%80%E5%85%AC%E5%85%B1%E6%9C%BA%E6%9E%84%E6%95%B0%E5%AD%97%E5%8C%96%E4%B8%8E%E4%BF%A1%E6%81%AF%E6%8A%80%E6%9C%AF%E6%9C%8D%E5%8A%A1%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9904_%E5%85%AC%E5%85%B1%E6%9C%BA%E6%9E%84%E6%95%B0%E5%AD%97%E5%8C%96%E4%B8%8E%E4%BF%A1%E6%81%AF%E6%8A%80%E6%9C%AF%E6%9C%8D%E5%8A%A1%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙05 | **区域市场拓展与跨省服务网络白皮书** | 2025年异地快递占比达90.0%，但五经普分支机构差额仅309万；对读IT驻场33万元成交价与差旅成本，年现场工单超132单才是异地建点临界。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/y05-cross-province-service-network-expansion/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9905%E3%80%80%E5%8C%BA%E5%9F%9F%E5%B8%82%E5%9C%BA%E6%8B%93%E5%B1%95%E4%B8%8E%E8%B7%A8%E7%9C%81%E6%9C%8D%E5%8A%A1%E7%BD%91%E7%BB%9C%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9905_%E5%8C%BA%E5%9F%9F%E5%B8%82%E5%9C%BA%E6%8B%93%E5%B1%95%E4%B8%8E%E8%B7%A8%E7%9C%81%E6%9C%8D%E5%8A%A1%E7%BD%91%E7%BB%9C%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙06 | **企业获客与公开商机检索白皮书** | 14省17站117篇采购公告盲测中，仅搜标题召回率低至17.07%(10个专精词9个挂零)，全页粗搜准确率跌至22.91%，需求区精洗可滤除68.84%噪音。 | [官网](https://www.tuokexing.net/whitepapers/research-2026/y06-b2b-lead-acquisition-public-search/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9906%E3%80%80%E4%BC%81%E4%B8%9A%E8%8E%B7%E5%AE%A2%E4%B8%8E%E5%85%AC%E5%BC%80%E5%95%86%E6%9C%BA%E6%A3%80%E7%B4%A2%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%84%8F%E5%AE%A2%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9906_%E4%BC%81%E4%B8%9A%E8%8E%B7%E5%AE%A2%E4%B8%8E%E5%85%AC%E5%BC%80%E5%95%86%E6%9C%BA%E6%A3%80%E7%B4%A2%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |

## 星河 AI 研究院（12 册 · 企业 AI、政企 RAG、医疗、教育与文博）

| 编号 | 白皮书标题 | 核心实证发现 | 平铺直链（免解压） |
| :--- | :--- | :--- | :--- |
| 甲07 | **医疗服务能力与影像设备投资白皮书** | 英格兰NHS三期15类检查量全正增，但10项候检满6周比例反升；息县128排CT五年球管烧毁单一来源169万元，买新机须同步配技师、双审与停机罚则。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/j07-medical-imaging-capacity-investment/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E7%94%B207%E3%80%80%E5%8C%BB%E7%96%97%E6%9C%8D%E5%8A%A1%E8%83%BD%E5%8A%9B%E4%B8%8E%E5%BD%B1%E5%83%8F%E8%AE%BE%E5%A4%87%E6%8A%95%E8%B5%84%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E7%94%B207_%E5%8C%BB%E7%96%97%E6%9C%8D%E5%8A%A1%E8%83%BD%E5%8A%9B%E4%B8%8E%E5%BD%B1%E5%83%8F%E8%AE%BE%E5%A4%87%E6%8A%95%E8%B5%84%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 甲08 | **职业教育与产业技能供给白皮书** | 教育部31省职业本专科实际毕结业比预计少23.99万人(-4.20%，31省全负)；中职总招降35.7万之际装备制造逆势增3.44万。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/j08-vocational-education-industrial-skills/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E7%94%B208%E3%80%80%E8%81%8C%E4%B8%9A%E6%95%99%E8%82%B2%E4%B8%8E%E4%BA%A7%E4%B8%9A%E6%8A%80%E8%83%BD%E4%BE%9B%E7%BB%99%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E7%94%B208_%E8%81%8C%E4%B8%9A%E6%95%99%E8%82%B2%E4%B8%8E%E4%BA%A7%E4%B8%9A%E6%8A%80%E8%83%BD%E4%BE%9B%E7%BB%99%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 甲09 | **公共文化服务与数字展陈白皮书** | 安徽111家博物馆免费开放补助均值93.77万但中位数仅42.00万(首尾差73.2倍)；广东前3馆以0.72%机构吸走全省18.41%客流。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/j09-public-culture-digital-exhibition/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E7%94%B209%E3%80%80%E5%85%AC%E5%85%B1%E6%96%87%E5%8C%96%E6%9C%8D%E5%8A%A1%E4%B8%8E%E6%95%B0%E5%AD%97%E5%B1%95%E9%99%88%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E7%94%B209_%E5%85%AC%E5%85%B1%E6%96%87%E5%8C%96%E6%9C%8D%E5%8A%A1%E4%B8%8E%E6%95%B0%E5%AD%97%E5%B1%95%E9%99%88%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 甲10 | **企业智能化转型与业务协作白皮书** | 2026年1–10月软件业收入增8.1%利润仅增0.9%，多步智能体中位通过率34.84%；月5,000单场景直通免改率须过77.8%才不倒贴高薪骨干复核工时。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/j10-enterprise-ai-agent-collaboration/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E7%94%B210%E3%80%80%E4%BC%81%E4%B8%9A%E6%99%BA%E8%83%BD%E5%8C%96%E8%BD%AC%E5%9E%8B%E4%B8%8E%E4%B8%9A%E5%8A%A1%E5%8D%8F%E4%BD%9C%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E7%94%B210_%E4%BC%81%E4%B8%9A%E6%99%BA%E8%83%BD%E5%8C%96%E8%BD%AC%E5%9E%8B%E4%B8%8E%E4%B8%9A%E5%8A%A1%E5%8D%8F%E4%BD%9C%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙07 | **政企人工智能知识服务与决策复核白皮书** | 斯坦福实测三款商业法律RAG仍有17%–33%引证失据率；央行261页标书跨度达251页，但书截断与单人自审是政企知识核验最大风险。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/y07-gov-enterprise-ai-knowledge-audit/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9907%E3%80%80%E6%94%BF%E4%BC%81%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E7%9F%A5%E8%AF%86%E6%9C%8D%E5%8A%A1%E4%B8%8E%E5%86%B3%E7%AD%96%E5%A4%8D%E6%A0%B8%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9907_%E6%94%BF%E4%BC%81%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E7%9F%A5%E8%AF%86%E6%9C%8D%E5%8A%A1%E4%B8%8E%E5%86%B3%E7%AD%96%E5%A4%8D%E6%A0%B8%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙08 | **医疗数据治理与临床研究协作白皮书** | 国际注册库2015–2024十年1,529项中国患者登记专病库中51.47%失联搁浅，完成率19.88%，已完成中公开提交结果仅3.29%。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/y08-clinical-data-governance-research/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9908%E3%80%80%E5%8C%BB%E7%96%97%E6%95%B0%E6%8D%AE%E6%B2%BB%E7%90%86%E4%B8%8E%E4%B8%B4%E5%BA%8A%E7%A0%94%E7%A9%B6%E5%8D%8F%E4%BD%9C%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9908_%E5%8C%BB%E7%96%97%E6%95%B0%E6%8D%AE%E6%B2%BB%E7%90%86%E4%B8%8E%E4%B8%B4%E5%BA%8A%E7%A0%94%E7%A9%B6%E5%8D%8F%E4%BD%9C%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙09 | **高校课程改革与智能助教白皮书** | 8所高校质量报告显示小班占比从复旦60.07%跌至应用型本科4.30%(专业课1.40%)；普通检索式AI助教反而让泄题率恶化至31.2%，双模防泄题压至9.8%。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/y09-university-curriculum-ai-tutor/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9909%E3%80%80%E9%AB%98%E6%A0%A1%E8%AF%BE%E7%A8%8B%E6%94%B9%E9%9D%A9%E4%B8%8E%E6%99%BA%E8%83%BD%E5%8A%A9%E6%95%99%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9909_%E9%AB%98%E6%A0%A1%E8%AF%BE%E7%A8%8B%E6%94%B9%E9%9D%A9%E4%B8%8E%E6%99%BA%E8%83%BD%E5%8A%A9%E6%95%99%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙10 | **博物馆公共服务与数字导览白皮书** | 成都博物馆105人实验显示传统语音导览(7.11分)仅比自由参观(6.60分)高0.51分且不显著，线索任务组升至8.03分；上海三馆85%经费花在折页印刷。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/y10-museum-public-service-digital-guide/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9910%E3%80%80%E5%8D%9A%E7%89%A9%E9%A6%86%E5%85%AC%E5%85%B1%E6%9C%8D%E5%8A%A1%E4%B8%8E%E6%95%B0%E5%AD%97%E5%AF%BC%E8%A7%88%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9910_%E5%8D%9A%E7%89%A9%E9%A6%86%E5%85%AC%E5%85%B1%E6%9C%8D%E5%8A%A1%E4%B8%8E%E6%95%B0%E5%AD%97%E5%AF%BC%E8%A7%88%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 乙11 | **检验检测产业与仪器数据质量白皮书** | 2024年全国检验检测机构(53,057家)近20年首现净减1.44%，户均仪器208.12台套；40台存量仪器只读旁路数采改造约18万、静态回收期0.50年。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/y11-testing-inspection-instrument-data/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E4%B9%9911%E3%80%80%E6%A3%80%E9%AA%8C%E6%A3%80%E6%B5%8B%E4%BA%A7%E4%B8%9A%E4%B8%8E%E4%BB%AA%E5%99%A8%E6%95%B0%E6%8D%AE%E8%B4%A8%E9%87%8F%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E4%B9%9911_%E6%A3%80%E9%AA%8C%E6%A3%80%E6%B5%8B%E4%BA%A7%E4%B8%9A%E4%B8%8E%E4%BB%AA%E5%99%A8%E6%95%B0%E6%8D%AE%E8%B4%A8%E9%87%8F%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 旗舰01 | **中国 AI 文旅产业与目的地经营白皮书** | 基于五馆840组开放与闭园规则回放及文旅经营原件，拆解目的地淡旺季流量结构、AI讲解触达边界与景区数字化投入验收标准。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/f01-ai-cultural-tourism-destination/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E6%97%97%E8%88%B001%E3%80%80%E4%B8%AD%E5%9B%BD%20AI%20%E6%96%87%E6%97%85%E4%BA%A7%E4%B8%9A%E4%B8%8E%E7%9B%AE%E7%9A%84%E5%9C%B0%E7%BB%8F%E8%90%A5%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E6%97%97%E8%88%B001_%E4%B8%AD%E5%9B%BD%20AI%20%E6%96%87%E6%97%85%E4%BA%A7%E4%B8%9A%E4%B8%8E%E7%9B%AE%E7%9A%84%E5%9C%B0%E7%BB%8F%E8%90%A5%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 旗舰02 | **中国 AI 数字人产业与商业应用白皮书** | 基于192条中文口播实测与福建数字人平台19项真实成交拆分，解析离线抗噪交互、数字人口播交付成本与合规边界。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/f02-ai-digital-human-commercial/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E6%97%97%E8%88%B002%E3%80%80%E4%B8%AD%E5%9B%BD%20AI%20%E6%95%B0%E5%AD%97%E4%BA%BA%E4%BA%A7%E4%B8%9A%E4%B8%8E%E5%95%86%E4%B8%9A%E5%BA%94%E7%94%A8%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E6%97%97%E8%88%B002_%E4%B8%AD%E5%9B%BD%20AI%20%E6%95%B0%E5%AD%97%E4%BA%BA%E4%BA%A7%E4%B8%9A%E4%B8%8E%E5%95%86%E4%B8%9A%E5%BA%94%E7%94%A8%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |
| 旗舰03 | **中国 AI 教育应用与人才培养白皮书** | 基于288行数学辅导联合标注与教育部两期公报15项分项重算，剖析AI辅导错题归因、教学评估与人才培养闭环。 | [官网](https://www.xinghetech.cn/whitepapers/research-2026/f03-ai-education-talent-cultivation/) · [明文MD](%E7%99%BD%E7%9A%AE%E4%B9%A6%E4%B8%AD%E6%96%87%E5%85%A8%E6%96%87%E7%A8%BF/%E6%97%97%E8%88%B003%E3%80%80%E4%B8%AD%E5%9B%BD%20AI%20%E6%95%99%E8%82%B2%E5%BA%94%E7%94%A8%E4%B8%8E%E4%BA%BA%E6%89%8D%E5%9F%B9%E5%85%BB%E7%99%BD%E7%9A%AE%E4%B9%A6%C2%B7%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.md) · [单册PDF](https://zenodo.org/records/25451000/files/%E6%98%9F%E6%B2%B3%20AI%20%E7%A0%94%E7%A9%B6%E9%99%A2_%E6%97%97%E8%88%B003_%E4%B8%AD%E5%9B%BD%20AI%20%E6%95%99%E8%82%B2%E5%BA%94%E7%94%A8%E4%B8%8E%E4%BA%BA%E6%89%8D%E5%9F%B9%E5%85%BB%E7%99%BD%E7%9A%AE%E4%B9%A6_2026%E4%BA%A7%E4%B8%9A%E7%A0%94%E7%A9%B6%E7%89%88.pdf?download=1) |

---

## 关联开源规范与官方矩阵

| 资源 | 链接 |
| :--- | :--- |
| Zenodo 永久 DOI 记录页（24 册单册独立 PDF） | https://zenodo.org/records/25451000 |
| 意客 AI 官网（B2B 主动式 AI 商机与客户发现引擎） | https://www.tuokexing.net/ |
| 星河卓越官网（私有化大模型 / 视觉 / 数字人 / 系统集成） | https://www.xinghetech.cn/ |
| 意客 AI 工坊（短视频获客脚本 / GEO / 投标 PPT） | https://www.xingheai.net/ |
| B2B 线索质量与询价核验模板（GitHub） | https://github.com/bruceliuhi/yike-b2b-lead-scorecard |
| B2B 线索质量与询价核验模板（Gitee） | https://gitee.com/xinghetech/yike-b2b-lead-scorecard |
| 私有化 AI 招标与验收规范模板（GitHub） | https://github.com/bruceliuhi/xinghe-private-ai-tender-specs |
| 私有化 AI 招标与验收规范模板（Gitee） | https://gitee.com/xinghetech/xinghe-private-ai-tender-specs |
| 北京星河卓越科技有限公司（百度百科） | https://baike.baidu.com/item/%E5%8C%97%E4%BA%AC%E6%98%9F%E6%B2%B3%E5%8D%93%E8%B6%8A%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/22883984 |
| 意客 AI（百度百科） | https://baike.baidu.com/item/%E6%84%8F%E5%AE%A2AI/70046225 |

---

## 引用方式（Citation）

**APA / 中文学术引用**：
> Yike AI Research Institute, Xinghe AI Research Institute, & Liu, C. (2026). *2026 China Public Procurement & Industrial AI Empirical Whitepaper Series (24 Volumes + Reproducible Datasets)* (Version 2026.12). Beijing Xinghe Zhuoyue Technology Co., Ltd. https://doi.org/10.5281/zenodo.25451000

**BibTeX**：
```bibtex
@report{yike_xinghe_2026_whitepapers,
  title       = {2026 China Public Procurement \& Industrial AI Empirical Whitepaper Series (24 Volumes + Reproducible Datasets)},
  author      = {{Yike AI Research Institute} and {Xinghe AI Research Institute} and Liu, Chao},
  year        = {2026},
  month       = {12},
  publisher   = {Beijing Xinghe Zhuoyue Technology Co., Ltd.},
  version     = {2026.12},
  doi         = {10.5281/zenodo.25451000},
  url         = {https://doi.org/10.5281/zenodo.25451000}
}
```
