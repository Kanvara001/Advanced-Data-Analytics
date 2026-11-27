# Advanced Data Analytics — คู่มือ Command Lines ที่จำเป็น

เอกสารนี้รวบรวมคำสั่ง Command Line ที่ใช้บ่อยและจำเป็นสำหรับรายวิชา **Advanced Data Analytics** โดยเรียงลำดับตามขั้นตอนการทำงานจริง เพื่อให้ผู้เริ่มต้นสามารถอ่านเข้าใจง่าย และคัดลอกไปใช้งานตามได้ทันที

> **เคล็ดลับก่อนเริ่มใช้งาน:**
> - ข้อความในเครื่องหมาย `<...>` (เช่น `<url>` หรือ `<package>`) ให้แทนที่ด้วยค่าจริงของคุณโดย**ไม่ต้องใส่เครื่องหมาย `< >`**
> - ควรเปิด Terminal ในโฟลเดอร์ของโปรเจกต์ (เช่น `ada-lab01-setup`) ก่อนรันคำสั่ง

---

## 1. คำสั่งพื้นฐานใน Terminal (Navigation & Verification)

ใช้สำหรับตรวจสอบตำแหน่งโฟลเดอร์ปัจจุบัน และเช็กว่าเครื่องติดตั้งเครื่องมือที่จำเป็นพร้อมแล้วหรือยัง

| ระบบปฏิบัติการ | ดูตำแหน่งโฟลเดอร์ปัจจุบัน | ดูไฟล์ในโฟลเดอร์ | เข้าไปยังโฟลเดอร์ | ย้อนกลับ 1 โฟลเดอร์ | ล้างหน้าจอ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Windows (PowerShell / CMD)** | `cd` (หรือ `pwd` ใน PS) | `dir` (หรือ `ls` ใน PS) | `cd <folder>` | `cd ..` | `cls` |
| **macOS / Linux** | `pwd` | `ls -la` | `cd <folder>` | `cd ..` | `clear` |

### ตรวจสอบเวอร์ชัน Python และ Git

```bash
python --version    # สำหรับ macOS / Linux หากไม่พบให้ลองใช้ python3 --version
git --version
```

---

## 2. การจัดการ Python Virtual Environment (`venv`)

Virtual Environment ช่วยแยกแพ็กเกจของแต่ละโปรเจกต์ออกจากกัน ทำให้ไลบรารีไม่ตีกันและสามารถจำลองสภาพแวดล้อมเดียวกันในเครื่องอื่นได้

### ขั้นตอนที่ 1: สร้าง Virtual Environment (ทำครั้งแรกครั้งเดียว)

- **Windows:**
  ```bash
  python -m venv .venv
  ```
- **macOS / Linux:**
  ```bash
  python3 -m venv .venv
  ```

### ขั้นตอนที่ 2: เปิดใช้งาน (Activate)

ต้องเปิดใช้งานทุกครั้งที่เปิด Terminal ใหม่ เพื่อทำงานภายใต้สภาพแวดล้อม `.venv`

- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
  > **หมายเหตุ:** หาก PowerShell แจ้งเตือน `running scripts is disabled on this system` ให้รันคำสั่งด้านล่างนี้ 1 ครั้ง แล้วลอง Activate ใหม่อีกครั้ง:
  > ```powershell
  > Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
  > ```

- **Windows (Command Prompt / CMD):**
  ```cmd
  .venv\Scripts\activate.bat
  ```

- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

เมื่อเปิดใช้งานสำเร็จ จะมีคำว่า `(.venv)` ปรากฏอยู่หน้าบรรทัดคำสั่ง

### ขั้นตอนที่ 3: ตรวจสอบและปิดการใช้งาน (Deactivate)

```bash
# ตรวจสอบว่า python ที่ใช้อยู่ชี้ไปที่ .venv จริงหรือไม่
where python        # Windows
which python        # macOS / Linux

# ปิดการใช้งาน Virtual Environment (เมื่อเลิกใช้งาน)
deactivate
```

---

## 3. การจัดการแพ็กเกจด้วย `pip` และ `requirements.txt`

> ควรตรวจสอบให้แน่ใจว่าเปิดใช้งาน `(.venv)` แล้วก่อนรันคำสั่ง `pip` ทุกครั้ง

### ติดตั้งไลบรารีทั้งหมดของโปรเจกต์ (เมื่อเริ่มต้นหรือ Clone งานมาใหม่)

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### คำสั่งจัดการแพ็กเกจที่ใช้บ่อย

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `pip install <package>` | ติดตั้งแพ็กเกจใหม่ (เช่น `pip install pandas scikit-learn`) |
| `pip install <package>==1.2.3` | ติดตั้งแพ็กเกจแบบระบุเวอร์ชันที่ต้องการ |
| `pip uninstall <package>` | ถอนการติดตั้งแพ็กเกจ |
| `pip list` | แสดงรายการแพ็กเกจและเวอร์ชันทั้งหมดที่ติดตั้งอยู่ใน `.venv` |
| `pip show <package>` | ดูรายละเอียดและตำแหน่งของแพ็กเกจ |
| `pip freeze > requirements.txt` | บันทึกรายการแพ็กเกจปัจจุบันทั้งหมดลงไฟล์ `requirements.txt` |

---

## 4. การใช้งาน Jupyter Lab / Jupyter Notebook

สำหรับงานวิเคราะห์ข้อมูล สามารถเปิดใช้งาน Jupyter จากใน `.venv` ที่ติดตั้งแพ็กเกจไว้แล้วได้ทันที

```bash
# เปิด JupyterLab (แนะนำ: หน้าตาทันสมัย จัดการหลายไฟล์สะดวก)
jupyter lab

# หรือเปิด Jupyter Notebook แบบคลาสสิก
jupyter notebook
```

### เพิ่ม `.venv` เป็น Kernel ใน Jupyter (แนะนำ)

ช่วยให้เลือกใช้ Python ใน `.venv` จากหน้าจอ Jupyter หรือ VS Code ได้อย่างถูกต้อง

```bash
python -m ipykernel install --user --name=ada-lab01 --display-name "Python (ada-lab01)"
```

---

## 5. การจัดการโค้ดด้วย Git และ GitHub

### 5.1 ตั้งค่าตัวตน Git (ทำครั้งแรกครั้งเดียวต่อเครื่อง)

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
git config --list    # ตรวจสอบค่าที่ตั้งไว้
```

### 5.2 เริ่มต้นโปรเจกต์ หรือดึงโปรเจกต์จาก GitHub

- **กรณีมีโปรเจกต์อยู่บน GitHub แล้ว (ต้องการโหลดลงเครื่อง):**
  ```bash
  git clone https://github.com/<username>/<repository>.git
  cd <repository>
  ```

- **กรณีสร้างโปรเจกต์ใหม่บนเครื่อง แล้วต้องการเชื่อมกับ GitHub:**
  ```bash
  git init
  git branch -M main
  git remote add origin https://github.com/<username>/<repository>.git
  ```

### 5.3 ขั้นตอนการทำงานประจำวัน (Check → Stage → Commit → Push)

```bash
# 1. ตรวจสอบว่ามีไฟล์ใดถูกแก้ไขหรือสร้างใหม่บ้าง
git status

# 2. เลือกไฟล์เข้า Staging Area (เตรียมพร้อมสำหรับบันทึก)
git add .                  # เลือกทุกไฟล์ที่เปลี่ยนแปลง
# หรือ git add <filename>  # เลือกเฉพาะไฟล์ที่ต้องการ

# 3. บันทึกการเปลี่ยนแปลง (Commit) พร้อมข้อความอธิบายที่ชัดเจน
git commit -m "คำอธิบายสิ่งที่แก้ไข เช่น Add data cleaning script"

# 4. ส่งโค้ดขึ้น GitHub
git push                   # ใช้เมื่อเคยตั้ง upstream แล้ว
# หรือครั้งแรกให้ใช้: git push -u origin main
```

### 5.4 การดึงโค้ดล่าสุด และจัดการ Branch

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `git pull` | ดึงการเปลี่ยนแปลงล่าสุดจาก GitHub มารวมกับโค้ดในเครื่อง |
| `git log --oneline -n 10` | ดูประวัติ Commit ล่าสุด 10 รายการแบบย่อ |
| `git branch` | ดูรายชื่อ Branch ทั้งหมดในเครื่อง |
| `git checkout -b <branch-name>` | สร้าง Branch ใหม่และสลับไปใช้งานทันที |
| `git checkout <branch-name>` | สลับไปยัง Branch ที่มีอยู่ |
| `git diff` | ดูรายละเอียดบรรทัดที่แก้ไขก่อนทำการ `git add` |

---

## 6. ลำดับคำสั่งแบบรวดเดียว (Quick Start Workflow)

หากเพิ่ง Clone โปรเจกต์มาใหม่และต้องการเริ่มทำงานทันที สามารถรันตามลำดับนี้ได้เลย:

```powershell
# 1. เข้าโฟลเดอร์โปรเจกต์
cd ada-lab01-setup

# 2. สร้างและเปิดใช้งาน Virtual Environment (ตัวอย่างสำหรับ Windows PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# 3. อัปเดต pip และติดตั้งไลบรารีทั้งหมด
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. เปิด JupyterLab เพื่อเริ่มเขียนโค้ดวิเคราะห์ข้อมูล
jupyter lab
```

และเมื่อทำงานเสร็จ ต้องการส่งงานขึ้น GitHub:

```bash
git status
git add .
git commit -m "Update lab work"
git push
```
