"""CSV 与 Excel 互转工具。

依赖: pip install pandas openpyxl
"""

import argparse
import os

import pandas as pd


def read_csv(path):
    for enc in ("utf-8-sig", "gbk", "utf-8", "latin1"):
        try:
            return pd.read_csv(path, encoding=enc)
        except UnicodeDecodeError:
            continue
    raise ValueError(f"无法识别编码: {path}")


def main():
    parser = argparse.ArgumentParser(description="CSV 与 Excel 互转")
    parser.add_argument("source", help="源文件或目录")
    parser.add_argument("--to", choices=["xlsx", "csv"], required=True)
    parser.add_argument("--out", default="output", help="输出目录")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    files = ([args.source] if os.path.isfile(args.source)
             else [os.path.join(args.source, f) for f in os.listdir(args.source)])

    for path in files:
        base = os.path.splitext(os.path.basename(path))[0]
        if args.to == "xlsx" and path.lower().endswith(".csv"):
            df = read_csv(path)
            target = os.path.join(args.out, base + ".xlsx")
            df.to_excel(target, index=False)
        elif args.to == "csv" and path.lower().endswith((".xlsx", ".xls")):
            df = pd.read_excel(path)
            target = os.path.join(args.out, base + ".csv")
            df.to_csv(target, index=False, encoding="utf-8-sig")
        else:
            continue
        print(f"已转换: {path} -> {target}")


if __name__ == "__main__":
    main()
