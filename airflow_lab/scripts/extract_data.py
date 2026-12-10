"""
extract_data.py — Script ที่ใช้ argparse รับ parameter จาก command line
ตัวอย่าง: python3 extract_data.py --category Electronics --date 2024-01-01 --min-amount 100

เรียกจาก Airflow ด้วย BashOperator:
  bash_command="python3 .../scripts/extract_data.py --category {{ params.category }} --date {{ ds }}"

- แบบฝึกหัด 5.1: เพิ่ม --min-amount (float, default 0) กรองเฉพาะแถวที่ amount >= min_amount
"""

import argparse
import os
import sys
import json
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent.parent / "data" / "sales_sample.csv"


def extract(category: str, date: str, min_amount: float = 0.0) -> dict:
    """กรองข้อมูลตาม category และ min_amount แล้วบันทึกสรุปผล"""
    if not os.path.exists(DATA_PATH):
        print(f"[extract] ERROR: ไม่พบไฟล์ {DATA_PATH}", file=sys.stderr)
        sys.exit(1)

    df = pd.read_csv(DATA_PATH)

    # กรองตาม category
    if category != "ALL":
        df = df[df["category"] == category]

    # แบบฝึกหัด 5.1: กรองเฉพาะแถวที่ amount >= min_amount ก่อนคำนวณ
    df = df[df["amount"] >= min_amount]

    result = {
        "category": category,
        "run_date": date,
        "min_amount": min_amount,
        "rows": len(df),
        "total_amount": float(df["amount"].sum()),
        "total_qty": int(df["quantity"].sum()),
    }

    print(f"[extract] category={category}, date={date}, min_amount={min_amount}")
    print(f"[extract] พบข้อมูล {result['rows']} แถว")
    print(f"[extract] ยอดรวม: {result['total_amount']:,.2f} บาท")
    print(f"[extract] RESULT_JSON={json.dumps(result)}")   # Airflow จะ capture output นี้

    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract sales data by category")
    parser.add_argument("--category", default="ALL", help="หมวดหมู่สินค้า เช่น Electronics")
    parser.add_argument("--date",     default="2024-01-01", help="วันที่รัน (YYYY-MM-DD)")
    parser.add_argument("--min-amount", type=float, default=0.0,
                        help="กรองเฉพาะแถวที่ amount >= ค่านี้ (default 0)")
    args = parser.parse_args()

    extract(args.category, args.date, args.min_amount)