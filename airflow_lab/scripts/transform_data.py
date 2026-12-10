"""
transform_data.py — Script ที่เขียนแบบ Airflow-friendly
รับ parameter ผ่าน function arguments (ไม่ใช้ argparse)

เรียกจาก Airflow ด้วย PythonOperator + op_kwargs:
  PythonOperator(
      task_id="transform",
      python_callable=transform_and_rank,
      op_kwargs={"top_n": 5, "category": "Electronics"},
  )


- แปลง top_n เป็น int (Jinja ใน op_kwargs ส่งมาเป็น string ทำให้ .head() เกิด TypeError)
- แบบฝึกหัด 5.2: push XCom key "top_category" (ชื่อ category อันดับ 1) แยกจาก "transform_result"
"""

import os
import sys
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent.parent / "data" / "sales_sample.csv"


def transform_and_rank(top_n: int = 5, category: str = "ALL", **context) -> dict:
    """
    จัดอันดับสินค้าขายดีตาม category

    Args:
        top_n:     จำนวนอันดับที่ต้องการ (default 5)
        category:  หมวดหมู่ที่ต้องการ ('ALL' = ทุกหมวด)
        **context: Airflow execution context (ds, run_id, ฯลฯ)

    Returns:
        dict ที่มี top products และ category stats
    """
    top_n = int(top_n)   # Jinja ส่งค่ามาเป็น string เช่น "5" จึงต้องแปลงก่อนใช้ .head()

    exec_date = context.get("ds", "N/A")
    print(f"[transform] execution date: {exec_date}")
    print(f"[transform] top_n={top_n}, category={category}")

    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"ไม่พบไฟล์: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)

    # กรอง category
    if category != "ALL":
        df = df[df["category"] == category]
        print(f"[transform] กรอง '{category}' ได้ {len(df)} แถว")

    # คำนวณรายได้ต่อ product (amount × quantity)
    df["revenue"] = df["amount"] * df["quantity"]

    # จัดอันดับ
    top_products = (
        df.groupby("product")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
    )

    print(f"\n[transform] Top {top_n} สินค้า (category={category}):")
    for rank, (product, revenue) in enumerate(top_products.items(), 1):
        print(f"  {rank}. {product:30s} {revenue:>10,.2f} บาท")

    # สรุปตามหมวด (เรียงจากมากไปน้อย)
    category_summary = (
        df.groupby("category")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .to_dict()
    )

    # แบบฝึกหัด 5.2: category อันดับ 1 (ตัวแรกของ dict ที่เรียงแล้ว)
    top_category = next(iter(category_summary), "N/A")

    result = {
        "top_products": top_products.to_dict(),
        "category_summary": {k: float(v) for k, v in category_summary.items()},
        "total_revenue": float(df["revenue"].sum()),
    }

    # ถ้ารันผ่าน Airflow — push ผ่าน XCom
    if "ti" in context:
        context["ti"].xcom_push(key="transform_result", value=result)
        context["ti"].xcom_push(key="top_category", value=top_category)
        print("[transform] push XCom 'transform_result' และ 'top_category' เรียบร้อย")

    return result


# เพื่อให้ทดสอบรันตรงจาก terminal ได้ด้วย
if __name__ == "__main__":
    transform_and_rank(top_n=3, category="ALL")