# csv-excel-converter

CSV 与 Excel 互转工具。读取 CSV 时依次尝试 utf-8-sig、gbk、utf-8、latin1 四种编码，便于处理来源不同的表格文件。

## 安装

```bash
pip install pandas openpyxl
```

## 用法

```bash
# CSV 转 Excel
python converter.py data.csv --to xlsx --out output

# Excel 转 CSV（支持目录批量处理）
python converter.py ./reports --to csv --out output
```

输出的 CSV 使用 utf-8-sig 编码，便于在 Excel 中直接打开且不出现中文乱码。
