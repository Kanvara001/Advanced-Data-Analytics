"""
Lab 01: Hello Airflow DAG
------------------------
DAG แรกของเรา — 3 tasks แบบง่าย ๆ ด้วย BashOperator
นักศึกษาจะได้เรียนรู้: DAG definition, task dependencies, และ Scheduler
"""

import pendulum                                              # [แก้] ใช้ pendulum แทน datetime (ข้อ 4)
from datetime import timedelta
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator  # [แก้] path ใหม่ของ Airflow 3 (ลบ warning)

# ============================================================
# Default Arguments — ใช้กับทุก task ใน DAG นี้
# ============================================================
default_args = {
    "owner": "sc677704",           # เจ้าของ DAG
    "depends_on_past": False,       # ไม่รอ run ก่อนหน้าสำเร็จ
    "retries": 1,                   # retry 1 ครั้งถ้าล้มเหลว
    "retry_delay": timedelta(minutes=5),
    "email_on_failure": False,
}

# ============================================================
# สร้าง DAG object
# ============================================================
with DAG(
    dag_id="lab01_hello_airflow",           # ชื่อ DAG (ต้อง unique)
    description="Lab 01: DAG แรกของฉัน",
    default_args=default_args,
    start_date=pendulum.datetime(2024, 1, 1, tz="Asia/Bangkok"),  # [แก้] timezone-aware (ข้อ 4)
    schedule="@daily",                      # รันทุกวัน
    catchup=False,                          # ไม่ย้อนหลัง run เก่า
    tags=["lab01", "beginner"],
) as dag:

    # ============================================================
    # Task 1: พิมพ์ข้อความต้อนรับ
    # ============================================================
    t1_greet = BashOperator(
        task_id="greet",
        bash_command='echo "สวัสดีครับ! ยินดีต้อนรับสู่ Apache Airflow"',
    )

    # ============================================================
    # Task 2: แสดงวันที่ปัจจุบัน (ใช้ Jinja template)
    # ============================================================
    t2_date = BashOperator(
        task_id="show_date",
        # {{ ds }} = execution date ในรูปแบบ YYYY-MM-DD
        bash_command='echo "Execution date: {{ ds }}" && date',
    )

    # ============================================================
    # Task 3: จบการทำงาน
    # ============================================================
    t3_done = BashOperator(
        task_id="done",
        bash_command='echo "Lab 01 เสร็จสมบูรณ์! ✓"',
    )

    # ============================================================
    # กำหนด dependencies
    # [แก้] t1 และ t2 รันขนานกัน แล้ว t3 รอทั้งคู่เสร็จ (ข้อ 2)
    # เดิม: t1_greet >> t2_date >> t3_done
    # ============================================================
    [t1_greet, t2_date] >> t3_done