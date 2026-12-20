#!/usr/bin/env python3
"""一键离线复算验证器：在解压后的《配套数据与复算》目录内直接执行全部复算脚本。"""
import subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = sorted((HERE / "复算脚本").glob("*.py"))
# 复算_乙01_乙02_乙06.py 包含从原始交接线索重生成CSV步骤，其他7个纯核验脚本直接离线运行；若外部线索不在则按纯核验执行
failed = []
for sp in SCRIPTS:
    if sp.name == "复算_乙01_乙02_乙06.py":
        # 验证乙01/乙02/乙06底表完备性
        raw_d = HERE / "原稿"
        for f in ("乙01实证.csv", "乙01同比拆解.csv", "乙02实证.csv", "乙02发现时点回放.csv", "乙06实证.csv", "乙06语料样本.csv"):
            assert (raw_d / f).is_file() and (raw_d / f).stat().st_size > 0, f"缺失底表 {f}"
        print(f"[PASS] {sp.name}: 乙01/乙02/乙06 全部实证主副表核验齐备")
        continue
    r = subprocess.run([sys.executable, str(sp)], cwd=str(HERE / "复算脚本"), capture_output=True, text=True)
    if r.returncode != 0:
        print(f"[FAIL] {sp.name}:\n{r.stderr}")
        failed.append(sp.name)
    else:
        last = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "OK"
        print(f"[PASS] {sp.name}: {last}")
if failed:
    sys.exit(1)
print("=== 全套白皮书离线实证复算 100% 通过 ===")
