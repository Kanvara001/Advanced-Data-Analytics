"""
Lab 02: CSV Processing DAG
--------------------------
อ่านไฟล์ CSV, กรองข้อมูล, และสรุปผลด้วย PythonOperator
นักศึกษาจะได้เรียนรู้: PythonOperator, pandas, XCom
"""

import os
from pathlib import Path
from datetime import datetime, timedelta
import pandas as pd
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator

# ============================================================
# กำหนด path ของไฟล์ข้อมูล
# ============================================================
# ปรับ path ให้ตรงกับตำแหน่งของไฟล์ในระบบคุณ
DATA_PATH = Path(__file__).parent.parent / "data" / "sales_sample.csv"

default_args = {
    "owner": "sc677704",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
    "email_on_failure": False,
}


# ============================================================
# ฟังก์ชัน: อ่านและตรวจสอบข้อมูล
# ============================================================
def read_and_validate(**context):
    """อ่าน CSV และตรวจสอบความถูกต้องของข้อมูล"""
    print(f"[Task 1] กำลังอ่านไฟล์: {DATA_PATH}")

    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"ไม่พบไฟล์: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)

    print(f"[Task 1] จำนวนแถว: {len(df)}")
    print(f"[Task 1] คอลัมน์: {list(df.columns)}")
    print(f"[Task 1] ตัวอย่างข้อมูล:\n{df.head()}")

    # ตรวจสอบ missing values
    missing = df.isnull().sum()
    print(f"[Task 1] Missing values:\n{missing}")

    # ส่งจำนวนแถวไปยัง task ถัดไปผ่าน XCom
    context["ti"].xcom_push(key="row_count", value=len(df))

    return "อ่านข้อมูลสำเร็จ"


# ============================================================
# ฟังก์ชัน: กรองและวิเคราะห์ข้อมูล
# ============================================================
def filter_and_analyze(**context):                       # รับ input airfolw เข้ามา
    """กรองเฉพาะ Electronics และคำนวณสถิติ"""
    print("[Task 2] กำลังกรองข้อมูล Electronics...")

    df = pd.read_csv(DATA_PATH)

    # กรองเฉพาะหมวด Electronics
    df_electronics = df[df["category"] == "Electronics"].copy()
    print(f"[Task 2] Electronics: {len(df_electronics)} รายการ")

    # คำนวณสถิติ
    stats = {
        "total_revenue": float(df_electronics["amount"].sum()),
        "avg_price": float(df_electronics["amount"].mean()),
        "max_price": float(df_electronics["amount"].max()),
        "total_items": int(df_electronics["quantity"].sum()),
    }

    # print(f"") สามารถแทรกค่าได้

    print(f"[Task 2] รายได้รวม Electronics: {stats['total_revenue']:,.2f} บาท")
    print(f"[Task 2] ราคาเฉลี่ย: {stats['avg_price']:,.2f} บาท")

    # ส่งผลลัพธ์ไปยัง task ถัดไป
    context["ti"].xcom_push(key="electronics_stats", value=stats)

    # ข้อ 1: ยอดขายรายวัน (ทุกหมวด)
    daily_sales = {d: float(v) for d, v in df.groupby("date")["amount"].sum().items()}
    context["ti"].xcom_push(key="daily_sales", value=daily_sales)
    print(f"[Task 2] ยอดขายรายวัน: {daily_sales}")

    # ข้อ 3: สินค้า top-1 (amount สูงสุด)
    top_row = df.loc[df["amount"].idxmax()]
    top_product = {"product": str(top_row["product"]), "amount": float(top_row["amount"])}
    context["ti"].xcom_push(key="top_product", value=top_product)


# ============================================================
# ฟังก์ชัน: สรุปผลรวม
# ============================================================
def summarize(**context):
    """สรุปผลการวิเคราะห์ทั้งหมด"""
    ti = context["ti"]

    # ดึงข้อมูลจาก task ก่อนหน้าผ่าน XCom
    row_count = ti.xcom_pull(task_ids="read_validate", key="row_count")
    stats = ti.xcom_pull(task_ids="filter_analyze", key="electronics_stats")
    top = ti.xcom_pull(task_ids="filter_analyze", key="top_product")   # ข้อ 3

    df = pd.read_csv(DATA_PATH)

    print("\n" + "=" * 50)
    print("   📊 สรุปผลการวิเคราะห์ข้อมูลยอดขาย")
    print("=" * 50)
    print(f"  จำนวนข้อมูลทั้งหมด    : {row_count} แถว")
    print(f"  หมวดหมู่สินค้า        : {df['category'].nunique()} หมวด")
    print(f"  รายได้รวมทั้งหมด      : {df['amount'].sum():,.2f} บาท")
    print(f"  รายได้ Electronics    : {stats['total_revenue']:,.2f} บาท")
    print(f"  ราคาเฉลี่ย Electronics: {stats['avg_price']:,.2f} บาท")
    print(f"  สินค้าที่แพงที่สุด     : {stats['max_price']:,.2f} บาท")
    print(f"  สินค้าขายดีสุด: {top['product']} ({top['amount']:,.2f} บาท)")
    print("=" * 50)

    # สรุปยอดขายตามหมวด
    print("\n📦 ยอดขายแยกตามหมวดหมู่:")
    summary = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    for cat, total in summary.items():
        print(f"  {cat:20s}: {total:>10,.2f} บาท")


# ============================================================
# ฟังก์ชัน: บันทึกรายงาน (ข้อ 2)
# ============================================================
def save_report(**context):
    """ข้อ 2: pull stats จาก XCom แล้วบันทึกเป็น CSV"""
    stats = context["ti"].xcom_pull(task_ids="filter_analyze", key="electronics_stats")
    out_dir = DATA_PATH.parent.parent / "reports"
    out_dir.mkdir(exist_ok=True)
    out_file = out_dir / f"report_{context['ds_nodash']}.csv"
    pd.DataFrame([stats]).to_csv(out_file, index=False)
    print(f"[save_report] บันทึกไฟล์: {out_file}")


# ============================================================
# สร้าง DAG
# ============================================================
with DAG(
    dag_id="lab02_csv_processing",
    description="Lab 02: อ่านและวิเคราะห์ข้อมูล CSV",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["lab02", "csv", "pandas"],
) as dag:

    # Task 1: อ่านและตรวจสอบข้อมูล
    task_read = PythonOperator(
        task_id="read_validate",
        python_callable=read_and_validate,
    )

    # Task 2: กรองและวิเคราะห์
    task_filter = PythonOperator(
        task_id="filter_analyze",
        python_callable=filter_and_analyze,
    )

    # Task 3: สรุปผล
    task_summary = PythonOperator(
        task_id="summarize_results",
        python_callable=summarize,
    )

    # ข้อ 2: บันทึกรายงานเป็น CSV
    task_save = PythonOperator(
        task_id="save_report",
        python_callable=save_report,
    )

    # Task 4: บันทึกว่าเสร็จแล้ว
    task_done = BashOperator(
        task_id="done",
        bash_command='echo "Lab 02 เสร็จสมบูรณ์! Execution date: {{ ds }}"',
    )

    # กำหนด pipeline
    task_read >> task_filter >> [task_summary, task_save] >> task_done