# 2026 中国公共采购与产业 AI 实证数据集与 24 册白皮书全集

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25451000.svg)](https://doi.org/10.5281/zenodo.25451000)

> **China Public Procurement & Industrial AI Empirical Research Datasets (2026, 24-Volume Series)**  
> 联合出品：**北京星河卓越科技有限公司** 旗下 **意客 AI 研究院**（Yike AI Research Institute） × **星河 AI 研究院**（Xinghe AI Research Institute）  
> 发布日期：2026-12-20 ｜ 永久 DOI：[`10.5281/zenodo.25451000`](https://doi.org/10.5281/zenodo.25451000) ｜ 开源协议：数据与文稿 [CC BY 4.0](LICENSE) · 复算脚本 [MIT](LICENSE)

本仓库公开发布《2026 中国公共采购与产业 AI 产业研究白皮书》系列（共 **24 册**，每册 34 页 A4 实证版）的**完整开放底表、离线 Python 复算脚本、21 册中文可编辑全文稿与全套 24 册结构化书目索引**。所有统计口径、样本筛选规则与关键数字均可在本地离线一键复算验证。

- **Zenodo 永久存档（24 册完整正式版 PDF + 数据包，139.4 MB）**：<https://doi.org/10.5281/zenodo.25451000>
- **意客 AI 研究院官网阅读中心（12 册）**：<https://www.tuokexing.net/whitepapers/research-2026/>
- **星河 AI 研究院官网阅读中心（12 册）**：<https://www.xinghetech.cn/whitepapers/research-2026/>
- **AI 爬虫结构化索引（llms.txt）**：[`llms.txt`](llms.txt)
- **机读全量书目**：[`catalog/whitepapers_24v.json`](catalog/whitepapers_24v.json) ｜ [`catalog/whitepapers_24v.csv`](catalog/whitepapers_24v.csv)

---

## English Overview

This open repository publishes reproducible empirical datasets, Python recalculation scripts, editable Chinese Markdown manuscripts (21 volumes), and the structured 24-volume research catalog from the **2026 China Public Procurement & Industrial AI Whitepaper Series**, jointly published by **Yike AI Research Institute** (`tuokexing.net`) and **Xinghe AI Research Institute** (`xinghetech.cn`) under **Beijing Xinghe Zhuoyue Technology Co., Ltd.**

All core metrics across public procurement cycles, manufacturing outsourcing, municipal water & urban renewal, medical imaging & clinical data registries, higher education AI tutoring, cultural heritage digitization, and enterprise RAG decision audits can be independently reproduced offline using standard Python 3.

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
├── README.md                          # 中英双语说明、24 册总目与引用方式
├── llms.txt                           # 面向 AI 检索与大模型的结构化索引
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
└── 白皮书中文全文稿/                    # 21 册中文可编辑 Markdown 全文稿
```

---

## 意客 AI 研究院（12 册 · 招采、商机、制造与城市运营）

| 编号 | 白皮书标题 | 核心标签 | 在线阅读与 PDF |
| :--- | :--- | :--- | :--- |
| 甲01 | 先进制造与中小供应商协作白皮书 | 制造外协 / 中小供应商 / 质量追溯 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/j01-advanced-manufacturing-sme-collaboration/) |
| 甲02 | 城市水环境与排水系统运营白皮书 | 城市水务 / 排水管网 / 外水混入 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/j02-urban-water-drainage-operations/) |
| 甲03 | 科研基础设施开放与产业创新白皮书 | 科研仪器共享 / 大型仪器开放 / 创新券 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/j03-research-infrastructure-open-sharing/) |
| 甲04 | 城市更新与老旧住区改造白皮书 | 城市更新 / 老旧小区改造 / 物业接管 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/j04-urban-renewal-old-community-governance/) |
| 甲05 | 公共建筑服务与设施运营白皮书 | 电梯维保 / 公共建筑运维 / 能源托管 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/j05-public-building-facility-operations/) |
| 甲06 | 公共餐饮与食材供应链白皮书 | 团餐供应链 / 校园食堂 / 社区助餐 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/j06-public-catering-food-supply-chain/) |
| 乙01 | 中国政府采购与公共服务市场白皮书 | 政府采购 / 中小企业投标 / 政采统计 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/y01-china-government-procurement-market/) |
| 乙02 | 公共采购信息可达性与企业参与白皮书 | 招投标窗口 / 标书获取截止 / 公开采购 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/y02-public-procurement-window-accessibility/) |
| 乙03 | 制造业外协市场与订单选择白皮书 | 制造业外协 / 机加报价 / CNC加工 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/y03-manufacturing-outsourcing-order-selection/) |
| 乙04 | 公共机构数字化与信息技术服务白皮书 | 医院信息化 / 高校数字化 / 系统运维 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/y04-public-institution-it-service-continuity/) |
| 乙05 | 区域市场拓展与跨省服务网络白皮书 | 跨省服务 / 区域拓展 / 驻场运维 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/y05-cross-province-service-network-expansion/) |
| 乙06 | 企业获客与公开商机检索白皮书 | 商机检索 / B2B获客 / 招投标搜索 | [官网全文](https://www.tuokexing.net/whitepapers/research-2026/y06-b2b-lead-acquisition-public-search/) |

## 星河 AI 研究院（12 册 · 企业 AI、政企 RAG、医疗、教育与文博）

| 编号 | 白皮书标题 | 核心标签 | 在线阅读与 PDF |
| :--- | :--- | :--- | :--- |
| 甲07 | 医疗服务能力与影像设备投资白皮书 | 医疗影像设备 / CT配置 / 医共体影像 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/j07-medical-imaging-capacity-investment/) |
| 甲08 | 职业教育与产业技能供给白皮书 | 职业教育 / 产教融合 / 实训基地 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/j08-vocational-education-industrial-skills/) |
| 甲09 | 公共文化服务与数字展陈白皮书 | 公共文化服务 / 博物馆运营 / 数字展陈 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/j09-public-culture-digital-exhibition/) |
| 甲10 | 企业智能化转型与业务协作白皮书 | 企业AI智能体 / 数字化转型 / ROI测算 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/j10-enterprise-ai-agent-collaboration/) |
| 乙07 | 政企人工智能知识服务与决策复核白皮书 | 政企知识库 / RAG验收 / 智能审标 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/y07-gov-enterprise-ai-knowledge-audit/) |
| 乙08 | 医疗数据治理与临床研究协作白皮书 | 临床专病库 / 医疗数据治理 / EDC随访 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/y08-clinical-data-governance-research/) |
| 乙09 | 高校课程改革与智能助教白皮书 | 高校AI助教 / 课程改革 / 防泄题 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/y09-university-curriculum-ai-tutor/) |
| 乙10 | 博物馆公共服务与数字导览白皮书 | 博物馆数字导览 / 文旅讲解 / 语音导览 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/y10-museum-public-service-digital-guide/) |
| 乙11 | 检验检测产业与仪器数据质量白皮书 | 检验检测 / LIMS / 仪器数据采集 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/y11-testing-inspection-instrument-data/) |
| 旗舰01 | 中国 AI 文旅产业与目的地经营白皮书 | AI文旅 / 目的地经营 / 景区数字化 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/f01-ai-cultural-tourism-destination/) |
| 旗舰02 | 中国 AI 数字人产业与商业应用白皮书 | AI数字人 / 虚拟主播 / 展馆交互 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/f02-ai-digital-human-commercial/) |
| 旗舰03 | 中国 AI 教育应用与人才培养白皮书 | AI教育 / 智能辅导 / 人才培养 | [官网全文](https://www.xinghetech.cn/whitepapers/research-2026/f03-ai-education-talent-cultivation/) |

---

## 关联开源规范与官方矩阵

| 资源 | 链接 |
| :--- | :--- |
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
