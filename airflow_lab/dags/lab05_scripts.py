"""
Lab 05: การเรียก External Script จาก Airflow
----------------------------------------------
แนวทางที่ 1 — BashOperator + argparse (--param)
แนวทางที่ 2 — PythonOperator + import function + op_kwargs

Pipeline:
  extract_bash ─► transform_python ─┬─► report_bash
                                    ├─► log_top
                                    └─► branch_sales ─┬─► high_sales
                                                      └─► low_sales

- ลบ provide_context=True (ถูกถอดออกจาก Airflow 2+/3 ทำให้ DAG โหลดไม่ผ่าน)
- ใช้ import จาก airflow.providers.standard 
- แบบฝึกหัด 5.1: เพิ่ม params min_amount และส่ง --min-amount ให้ extract_data.py
- แบบฝึกหัด 5.2: เพิ่ม task log_top pull XCom "top_category"
- แบบฝึกหัด 5.3: เพิ่ม BranchPythonOperator แยก high_sales / low_sales
"""

import sys
from pathlib import Path
from datetime import datetime, timedelta

from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import (
    PythonOperator,
    BranchPythonOperator,
)

# เพิ่ม path เพื่อ import script จาก folder scripts/
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from transform_data import transform_and_rank   # import function โดยตรง

# เกณฑ์แยกสาขาของแบบฝึกหัด 5.3 (บาท)
HIGH_SALES_THRESHOLD = 10000


# ============================================================
# Default arguments
# ============================================================
default_args = {
    "owner": "sc677704",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
    "email_on_failure": False,
}


# ============================================================
# แบบฝึกหัด 5.2: แสดง category อันดับ 1 จาก XCom
# ============================================================
def log_top(**context):
    top = context["ti"].xcom_pull(task_ids="transform_python", key="top_category")
    print(f"Top category: {top}")


# ============================================================
# แบบฝึกหัด 5.3: เลือกสาขาตามยอดขายของ category อันดับ 1
# ============================================================
def choose_branch(**context):
    ti = context["ti"]
    result = ti.xcom_pull(task_ids="transform_python", key="transform_result")
    top = ti.xcom_pull(task_ids="transform_python", key="top_category")

    sales = 0.0
    if result and top:
        sales = result["category_summary"].get(top, 0.0)

    chosen = "high_sales" if sales >= HIGH_SALES_THRESHOLD else "low_sales"
    print(f"[branch] top category = {top}, ยอดขาย = {sales:,.2f} บาท "
          f"(เกณฑ์ {HIGH_SALES_THRESHOLD:,} บาท) -> เลือก {chosen}")
    return chosen   # คืน task_id ของสาขาที่จะรัน (สาขาที่เหลือจะถูก skip)


# ============================================================
# สร้าง DAG
# ============================================================
with DAG(
    dag_id="lab05_scripts",
    description="Lab 05: เรียก external script ด้วย BashOperator และ PythonOperator",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    params={
        # ค่า default ที่ปรับได้ตอน Trigger DAG
        "category": "Electronics",
        "top_n": 5,
        "min_amount": 100.0,   # แบบฝึกหัด 5.1
    },
    tags=["lab", "scripts", "operator"],
) as dag:

    # Task 1: BashOperator เรียก extract_data.py ด้วย argparse
    task_extract = BashOperator(
        task_id="extract_bash",
        bash_command=(
            "python3 " + str(Path(__file__).parent.parent / "scripts" / "extract_data.py") + " "
            "--category {{ params.category }} "
            "--date {{ ds }} "
            "--min-amount {{ params.min_amount }}"
        ),
    )

    # Task 2: PythonOperator import function จาก transform_data.py
    # (function มี **context จึงได้รับ ds, ti ฯลฯ อัตโนมัติ ไม่ต้องใช้ provide_context)
    task_transform = PythonOperator(
        task_id="transform_python",
        python_callable=transform_and_rank,
        op_kwargs={
            "top_n":    "{{ params.top_n | int }}",   # Jinja ได้ string -> แปลง int ใน function
            "category": "{{ params.category }}",
        },
    )

    # Task 3: BashOperator สรุปผลจาก XCom ที่ task_transform push ไว้
    task_report = BashOperator(
        task_id="report_bash",
        bash_command=(
            "echo '=== Lab 05 Report ==='\n"
            "echo 'Execution date : {{ ds }}'\n"
            "echo 'Category       : {{ params.category }}'\n"
            "echo 'Top N          : {{ params.top_n }}'\n"
            "echo 'Transform done : {{ ti.xcom_pull(task_ids=\"transform_python\", key=\"transform_result\") != None }}'\n"
            "echo '====================='"
        ),
    )

    # แบบฝึกหัด 5.2
    task_log_top = PythonOperator(
        task_id="log_top",
        python_callable=log_top,
    )

    # แบบฝึกหัด 5.3
    task_branch = BranchPythonOperator(
        task_id="branch_sales",
        python_callable=choose_branch,
    )

    task_high = BashOperator(
        task_id="high_sales",
        bash_command='echo "High sales: category อันดับ 1 ยอดขาย >= 10,000 บาท"',
    )

    task_low = BashOperator(
        task_id="low_sales",
        bash_command='echo "Low sales: category อันดับ 1 ยอดขาย < 10,000 บาท"',
    )

    # กำหนด pipeline
    task_extract >> task_transform >> [task_report, task_log_top, task_branch]
    task_branch >> [task_high, task_low]