"""
Lab 04: Scheduled Daily Report DAG
------------------------------------
DAG รายงานประจำวัน พร้อม retry config และ notification
นักศึกษาจะได้เรียนรู้: scheduling, retries, SLA, task callbacks,
                        เขียน report file จริง ๆ

[แก้ไขจากไฟล์อาจารย์]
- ลบ import days_ago (ถูกถอดออกจาก Airflow 3 และไม่ได้ใช้)
- on_failure_callback ใช้ logical_date แทน execution_date (Airflow 3)
- แบบฝึกหัด 1: schedule จันทร์-ศุกร์ 08:00 ไทย = 01:00 UTC
- แบบฝึกหัด 2: on_failure_callback สร้างไฟล์ alerts/fail_{ds}.txt
- แบบฝึกหัด 3: เพิ่ม task export_csv บันทึก KPIs เป็น report_{ds_nodash}.csv
"""

import os
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator

# ============================================================
# กำหนด paths
# ============================================================
DATA_PATH = Path(__file__).parent.parent / "data" / "sales_sample.csv"
REPORT_DIR = Path(__file__).parent.parent / "reports"
ALERT_DIR = Path(__file__).parent.parent / "alerts"
# แยกโฟลเดอร์ย่อย เพื่อไม่ให้ชื่อ report_{ds_nodash}.csv ชนกับไฟล์ของ Lab 02
EXPORT_DIR = REPORT_DIR / "lab04"
os.makedirs(REPORT_DIR, exist_ok=True)
os.makedirs(ALERT_DIR, exist_ok=True)
os.makedirs(EXPORT_DIR, exist_ok=True)

# ============================================================
# Callback functions — เรียกเมื่อ task fail หรือ retry
# ============================================================
def on_failure_callback(context):
    """เรียกเมื่อ task ล้มเหลวครบ retry — ในระบบจริงอาจส่ง email หรือ Slack"""
    task_id = context["task_instance"].task_id
    dag_id = context["task_instance"].dag_id
    execution_date = context.get("logical_date")  # Airflow 3: ไม่มี execution_date
    exception = context.get("exception", "Unknown error")

    print(f"[ALERT] Task ล้มเหลว!")
    print(f"  DAG  : {dag_id}")
    print(f"  Task : {task_id}")
    print(f"  Date : {execution_date}")
    print(f"  Error: {exception}")
    print("[ALERT] ในระบบจริง: ส่ง Slack/Email notification ที่นี่")

    # แบบฝึกหัด 2: บันทึกไฟล์แจ้งเตือน alerts/fail_{ds}.txt
    ds = context.get("ds") or str(execution_date)[:10]
    alert_path = ALERT_DIR / f"fail_{ds}.txt"
    with open(alert_path, "w", encoding="utf-8") as f:
        f.write(f"dag_id: {dag_id}\n")
        f.write(f"task_id: {task_id}\n")
        f.write(f"execution_date: {execution_date}\n")
        f.write(f"error: {exception}\n")
    print(f"[ALERT] บันทึกไฟล์แจ้งเตือนที่: {alert_path}")


def on_retry_callback(context):
    """เรียกเมื่อ task กำลัง retry"""
    task_id = context["task_instance"].task_id
    try_number = context["task_instance"].try_number
    print(f"[RETRY] Task '{task_id}' กำลัง retry ครั้งที่ {try_number}...")


# ============================================================
# Default Args
# ============================================================
default_args = {
    "owner": "sc677704",
    "depends_on_past": False,
    "retries": 3,                               # retry สูงสุด 3 ครั้ง
    "retry_delay": timedelta(minutes=5),         # รอ 5 นาทีก่อน retry
    "retry_exponential_backoff": True,           # backoff: 5min, 10min, 20min
    "max_retry_delay": timedelta(minutes=30),    # รอสูงสุด 30 นาที
    "email_on_failure": False,                   # ปิด email (เปิดในระบบจริง)
    "email_on_retry": False,
    "on_failure_callback": on_failure_callback,
    "on_retry_callback": on_retry_callback,
    "execution_timeout": timedelta(minutes=30),  # timeout ถ้าทำงานนานเกิน
}


# ============================================================
# Task 1: เตรียมข้อมูล
# ============================================================
def prepare_data(**context):
    """โหลดและเตรียมข้อมูลสำหรับรายงาน"""
    execution_date = context["ds"]  # YYYY-MM-DD
    print(f"[prepare] เตรียมรายงานสำหรับวันที่: {execution_date}")

    if not os.path.exists(DATA_PATH):
        # สร้างข้อมูลตัวอย่างถ้าไม่มีไฟล์
        print("[prepare] ไม่พบไฟล์ข้อมูล — สร้างข้อมูลตัวอย่าง")
        import random
        rows = []
        categories = ["Electronics", "Furniture", "Books"]
        products = {
            "Electronics": ["Laptop", "Mouse", "Keyboard", "Monitor"],
            "Furniture": ["Chair", "Desk", "Lamp"],
            "Books": ["Python Book", "ML Book", "Statistics"],
        }
        for i in range(20):
            cat = random.choice(categories)
            prod = random.choice(products[cat])
            rows.append({
                "date": "2024-01-01",
                "product": prod,
                "category": cat,
                "amount": random.randint(400, 50000),
                "quantity": random.randint(1, 6),
            })
        df = pd.DataFrame(rows)
    else:
        df = pd.read_csv(DATA_PATH)

    print(f"[prepare] โหลดข้อมูลสำเร็จ: {len(df)} แถว")
    context["ti"].xcom_push(key="row_count", value=len(df))


# ============================================================
# Task 2: คำนวณ KPIs
# ============================================================
def calculate_kpis(**context):
    """คำนวณ Key Performance Indicators"""
    print("[kpi] กำลังคำนวณ KPIs...")

    # โหลดข้อมูล
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH)
    else:
        df = pd.DataFrame({
            "category": ["Electronics", "Furniture", "Books"] * 3,
            "amount": [10000, 5000, 1000, 15000, 8000, 2000, 20000, 3000, 500],
            "quantity": [2, 1, 5, 3, 2, 4, 1, 1, 6],
        })

    kpis = {
        "total_revenue": float(df["amount"].sum()),
        "total_orders": len(df),
        "avg_order_value": float(df["amount"].mean()),
        "total_items_sold": int(df["quantity"].sum()),
        "top_category": df.groupby("category")["amount"].sum().idxmax(),
        "top_category_revenue": float(
            df.groupby("category")["amount"].sum().max()
        ),
        "revenue_by_category": df.groupby("category")["amount"]
            .sum()
            .to_dict(),
    }

    # แปลง keys เป็น string สำหรับ XCom
    kpis["revenue_by_category"] = {
        str(k): float(v) for k, v in kpis["revenue_by_category"].items()
    }

    print(f"[kpi] รายได้รวม: {kpis['total_revenue']:,.2f} บาท")
    print(f"[kpi] หมวดยอดนิยม: {kpis['top_category']}")

    context["ti"].xcom_push(key="kpis", value=kpis)


# ============================================================
# Task 3: สร้างไฟล์รายงาน
# ============================================================
def generate_report(**context):
    """สร้างไฟล์รายงาน .txt สำหรับวันนี้"""
    ti = context["ti"]
    execution_date = context["ds"]
    kpis = ti.xcom_pull(task_ids="calculate_kpis", key="kpis")
    row_count = ti.xcom_pull(task_ids="prepare_data", key="row_count")

    report_path = os.path.join(REPORT_DIR, f"daily_report_{execution_date}.txt")

    report_content = f"""
╔══════════════════════════════════════════════════════╗
║          รายงานยอดขายประจำวัน (Daily Report)         ║
╠══════════════════════════════════════════════════════╣
║  วันที่รายงาน  : {execution_date}
║  สร้างโดย     : Apache Airflow (DAG: lab04_report)
╠══════════════════════════════════════════════════════╣
║  📊 สรุป KPIs
║  ─────────────────────────────────────────────────
║  รายได้รวม          : {kpis['total_revenue']:>12,.2f} บาท
║  จำนวน Orders       : {kpis['total_orders']:>12,} รายการ
║  มูลค่าเฉลี่ย/Order : {kpis['avg_order_value']:>12,.2f} บาท
║  สินค้าที่ขายได้    : {kpis['total_items_sold']:>12,} ชิ้น
╠══════════════════════════════════════════════════════╣
║  🏆 หมวดหมู่ยอดนิยม
║  ─────────────────────────────────────────────────
║  อันดับ 1: {kpis['top_category']:15s} = {kpis['top_category_revenue']:,.2f} บาท
║
║  รายได้แยกตามหมวดหมู่:"""

    for cat, revenue in kpis.get("revenue_by_category", {}).items():
        report_content += f"\n║    {cat:20s}: {revenue:>12,.2f} บาท"

    report_content += f"""
╠══════════════════════════════════════════════════════╣
║  Metadata
║  ─────────────────────────────────────────────────
║  แถวข้อมูล: {row_count or 'N/A'}
║  สถานะ: สำเร็จ ✓
╚══════════════════════════════════════════════════════╝
"""

    # เขียนไฟล์
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_content)

    print(report_content)
    print(f"\n[report] บันทึกรายงานที่: {report_path}")
    context["ti"].xcom_push(key="report_path", value=report_path)


# ============================================================
# Task 3.1 (แบบฝึกหัด 3): บันทึก KPIs เป็น CSV
# ============================================================
def export_csv(**context):
    """บันทึก KPIs เป็นไฟล์ report_{ds_nodash}.csv (1 แถว)"""
    ti = context["ti"]
    kpis = ti.xcom_pull(task_ids="calculate_kpis", key="kpis")

    row = {
        "report_date": context["ds"],
        "total_revenue": kpis["total_revenue"],
        "total_orders": kpis["total_orders"],
        "avg_order_value": kpis["avg_order_value"],
        "total_items_sold": kpis["total_items_sold"],
        "top_category": kpis["top_category"],
        "top_category_revenue": kpis["top_category_revenue"],
    }
    # แตกรายได้แยกหมวดเป็นคอลัมน์ revenue_<หมวด>
    for cat, revenue in kpis["revenue_by_category"].items():
        row[f"revenue_{cat}"] = revenue

    csv_path = EXPORT_DIR / f"report_{context['ds_nodash']}.csv"
    pd.DataFrame([row]).to_csv(csv_path, index=False, encoding="utf-8")

    print(f"[export] บันทึก KPIs เป็น CSV ที่: {csv_path}")
    context["ti"].xcom_push(key="csv_path", value=str(csv_path))


# ============================================================
# Task 4: ตรวจสอบและแจ้งผล
# ============================================================
def notify_completion(**context):
    """ตรวจสอบว่าไฟล์รายงานถูกสร้างแล้ว และแจ้ง 'completion'"""
    ti = context["ti"]
    report_path = ti.xcom_pull(task_ids="generate_report", key="report_path")

    if report_path and os.path.exists(report_path):
        file_size = os.path.getsize(report_path)
        print(f"[notify] ✅ รายงานพร้อมแล้ว!")
        print(f"[notify] Path: {report_path}")
        print(f"[notify] ขนาดไฟล์: {file_size} bytes")
        print("[notify] ในระบบจริง: ส่ง email แนบไฟล์รายงาน หรือ upload ไป S3")
    else:
        raise ValueError(f"ไม่พบไฟล์รายงาน: {report_path}")


# ============================================================
# สร้าง DAG
# ============================================================
with DAG(
    dag_id="lab04_daily_report",
    description="Lab 04: รายงานประจำวันพร้อม retry และ notification",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    # แบบฝึกหัด 1: จันทร์–ศุกร์ 08:00 ไทย = 01:00 UTC (UTC = เวลาไทย − 7)
    schedule="0 1 * * 1-5",
    catchup=False,
    tags=["lab", "report", "scheduled"],
    # SLA: แจ้งเตือนถ้า DAG ทำงานเกิน 1 ชั่วโมง
    # sla_miss_callback=sla_miss_handler,  # ใส่ callback ถ้าต้องการ
) as dag:

    task_prepare = PythonOperator(
        task_id="prepare_data",
        python_callable=prepare_data,
    )

    task_kpi = PythonOperator(
        task_id="calculate_kpis",
        python_callable=calculate_kpis,
    )

    task_report = PythonOperator(
        task_id="generate_report",
        python_callable=generate_report,
    )

    task_export = PythonOperator(
        task_id="export_csv",
        python_callable=export_csv,
    )

    task_notify = PythonOperator(
        task_id="notify_completion",
        python_callable=notify_completion,
    )

    task_cleanup = BashOperator(
        task_id="cleanup_old_reports",
        # ลบรายงานที่เก่าเกิน 7 วัน
        bash_command=f'find {REPORT_DIR} -name "daily_report_*.txt" -mtime +7 -delete && echo "Cleanup done"',
    )

    # Pipeline: prepare → kpi → [report, export_csv] → notify → cleanup
    task_prepare >> task_kpi >> [task_report, task_export] >> task_notify >> task_cleanup