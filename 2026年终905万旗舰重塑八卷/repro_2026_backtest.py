#!/usr/bin/env python3
"""Reproduce key aggregate metrics from the 2026 8-Volume Flagship Procurement Whitepapers (stdlib only)."""

LIVE_DB_ROWS = 9_053_966
LAKE_ROWS_2026 = 8_115_384
DEDUP_BID_CODES = 1_420_817
UNIQUE_BUYERS = 309_935

# 5-round rolling backtest on active Nov-Dec buyers vs top-20% historical frequent buyers
TOP20_RETENTION_MIN = 62.9
TOP20_RETENTION_MAX = 70.5
TOP20_COVERAGE_OF_NOV_DEC = 13.3

# Supplier concentration (109,702 distinct suppliers, 187,529 win pairs)
SUPPLIERS_TOTAL = 109_702
WIN_PAIRS_TOTAL = 187_529
CROSS_BUYER_SUPPLIERS = 25_809
CROSS_BUYER_WIN_PAIRS = 99_057
TOP10_SUPPLIER_SHARE = 1.0

# AI Agent procurement package-vs-app pricing ratio (real Hunan & benchmark docs)
AGENT_FULL_PACKAGE_PER_ITEM_WAN = 15.38  # 123万 / 8项
AGENT_APP_UNIT_WAN = 3.95

# Macro FY2025 Ministry of Finance scale (100M RMB)
GOV_PROC_TOTAL_YI = 33_200.0
DECENTRALIZED_SHARE = 78.12
OPEN_TENDER_SHARE = 77.49

def main() -> None:
    dedup_ratio = LAKE_ROWS_2026 / DEDUP_BID_CODES
    outside_list_share = round(100.0 - TOP20_COVERAGE_OF_NOV_DEC, 1)
    cross_buyer_pair_share = round(CROSS_BUYER_WIN_PAIRS / WIN_PAIRS_TOTAL * 100, 1)
    cross_buyer_vendor_share = round(CROSS_BUYER_SUPPLIERS / SUPPLIERS_TOTAL * 100, 1)
    agent_price_ratio = round(AGENT_FULL_PACKAGE_PER_ITEM_WAN / AGENT_APP_UNIT_WAN, 2)
    # Frechet lower bound: P(A cap B) >= max(0, P(A) + P(B) - 1)
    overlap_floor = round(max(0.0, DECENTRALIZED_SHARE + OPEN_TENDER_SHARE - 100.0), 2)

    print("=== 2026 八卷旗舰白皮书 · 离线口径复算结果 ===")
    print(f"实时主库公告总量     : {LIVE_DB_ROWS:,} 条 (约 905 万+)")
    print(f"2026年研究湖清洗量   : {LAKE_ROWS_2026:,} 条 -> 去重标号 {DEDUP_BID_CODES:,} 个 (合并倍数 {dedup_ratio:.2f}x)")
    print(f"去重采购买方总数     : {UNIQUE_BUYERS:,} 家 (覆盖全国 31 省)")
    print(f"高频名单外活跃买方   : {outside_list_share:.1f}% (前20%老名单仅覆盖 {TOP20_COVERAGE_OF_NOV_DEC:.1f}%)")
    print(f"跨买方供应商份额     : {cross_buyer_vendor_share:.1f}% 供应商拿下 {cross_buyer_pair_share:.1f}% 成交对 (Top10仅占 {TOP10_SUPPLIER_SHARE:.1f}%)")
    print(f"智能体整包/应用价差  : {agent_price_ratio:.2f} 倍 ({AGENT_FULL_PACKAGE_PER_ITEM_WAN:.2f}万 vs {AGENT_APP_UNIT_WAN:.2f}万)")
    print(f"分散x公开招标重合下界: >= {overlap_floor:.2f} 元/百元")

if __name__ == "__main__":
    main()
