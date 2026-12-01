# Advanced Data Analytics — คู่มือ Command Lines ที่จำเป็น

เอกสารนี้รวบรวมคำสั่ง Command Line ที่ใช้บ่อยและจำเป็นสำหรับรายวิชา **Advanced Data Analytics** โดยเรียงลำดับตามขั้นตอนการทำงานจริง เพื่อให้ผู้เริ่มต้นสามารถอ่านเข้าใจง่าย และคัดลอกไปใช้งานตามได้ทันที

> **เคล็ดลับก่อนเริ่มใช้งาน:**
> - ข้อความในเครื่องหมาย `<...>` (เช่น `<url>` หรือ `<package>`) ให้แทนที่ด้วยค่าจริงของคุณโดย**ไม่ต้องใส่เครื่องหมาย `< >`**
> - ควรเปิด Terminal ในโฟลเดอร์ของโปรเจกต์ (เช่น `Advanced-Data-Analytics`) ก่อนรันคำสั่ง

## สารบัญ

1. [คำสั่งพื้นฐานใน Terminal](#1-คำสั่งพื้นฐานใน-terminal-navigation--verification)
2. [การจัดการ Python Virtual Environment (`venv`)](#2-การจัดการ-python-virtual-environment-venv)
3. [การจัดการแพ็กเกจด้วย `pip`](#3-การจัดการแพ็กเกจด้วย-pip-และ-requirementstxt)
4. [การใช้งาน Jupyter](#4-การใช้งาน-jupyter-lab--jupyter-notebook)
5. [Git และ GitHub](#5-การจัดการโค้ดด้วย-git-และ-github)
6. [ขั้นตอนทำงานด้วย Branch แบบครบวงจร](#6-ขั้นตอนทำงานด้วย-branch-แบบครบวงจร)
7. [ปัญหาที่พบบ่อยและวิธีแก้](#7-ปัญหาที่พบบ่อยและวิธีแก้)
8. [Quick Start Workflow](#8-ลำดับคำสั่งแบบรวดเดียว-quick-start-workflow)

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

**แนวคิดพื้นฐาน**

| คำศัพท์ | ความหมาย |
| :--- | :--- |
| Repository (repo) | โฟลเดอร์โปรเจกต์ที่ Git ติดตามประวัติการเปลี่ยนแปลง |
| Commit | จุดบันทึกการเปลี่ยนแปลง 1 ครั้ง พร้อมข้อความอธิบาย |
| Branch | สายงานแยก ใช้ทดลองหรือพัฒนาฟีเจอร์โดยไม่กระทบสายหลัก (`main`) |
| Remote / `origin` | repo บน GitHub ที่เชื่อมกับ repo ในเครื่อง |
| Staging area | พื้นที่พักไฟล์ที่เลือกไว้ก่อน commit (ด้วย `git add`) |
| HEAD | ตำแหน่งปัจจุบันของคุณ (commit หรือ branch ที่กำลังใช้อยู่) |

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

### 5.3 ขั้นตอนการทำงานประจำวัน (Pull → Add → Commit → Push)

```bash
# 1. ดึงเวอร์ชันล่าสุดจาก GitHub ก่อนเริ่มงาน
git pull

# 2. ตรวจสอบว่ามีไฟล์ใดถูกแก้ไขหรือสร้างใหม่บ้าง
git status

# 3. เลือกไฟล์เข้า Staging Area (เตรียมพร้อมสำหรับบันทึก)
git add .                  # เลือกทุกไฟล์ที่เปลี่ยนแปลง
# หรือ git add <filename>  # เลือกเฉพาะไฟล์ที่ต้องการ

# 4. บันทึกการเปลี่ยนแปลง (Commit) พร้อมข้อความอธิบายที่ชัดเจน
git commit -m "คำอธิบายสิ่งที่แก้ไข เช่น Add data cleaning script"

# 5. ส่งโค้ดขึ้น GitHub
git push                   # ใช้เมื่อเคยตั้ง upstream แล้ว
# หรือครั้งแรกให้ใช้: git push -u origin main
```

### 5.4 ตรวจสอบสถานะและประวัติ

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `git status` | ดูไฟล์ที่แก้ไข ไฟล์ที่ staged และ branch ปัจจุบัน |
| `git diff` | ดูบรรทัดที่แก้ไขที่ยังไม่ได้ `git add` |
| `git diff --staged` | ดูบรรทัดที่ `git add` แล้วแต่ยังไม่ได้ commit |
| `git diff <branch1> <branch2>` | เปรียบเทียบความต่างระหว่างสอง branch |
| `git log` | ดูประวัติ commit แบบเต็ม (กด `q` เพื่อออก) |
| `git log --oneline -n 10` | ดูประวัติ commit ล่าสุด 10 รายการแบบย่อ |
| `git log --oneline --graph --all` | ดูประวัติทุก branch แบบกราฟ |
| `git show <commit-id>` | ดูรายละเอียดของ commit หนึ่งๆ |
| `git blame <file>` | ดูว่าแต่ละบรรทัดในไฟล์ถูกแก้โดยใครและเมื่อไร |

ความหมายของข้อความใน `git status`

| ข้อความ | ความหมาย |
| :--- | :--- |
| Untracked files | ไฟล์ใหม่ที่ Git ยังไม่ได้ติดตาม ต้อง `git add` ก่อน |
| Changes not staged for commit | ไฟล์ที่แก้ไขแล้วแต่ยังไม่ได้ add |
| Changes to be committed | ไฟล์ที่อยู่ใน staging area รอ commit |
| Your branch is ahead of 'origin/...' | มี commit ในเครื่องที่ยังไม่ได้ push |
| Your branch is behind 'origin/...' | บน GitHub มี commit ใหม่ที่ยังไม่ได้ pull |
| nothing to commit, working tree clean | ทุกอย่าง commit แล้ว ไม่มีอะไรค้าง |

### 5.5 Pull, Fetch และ Push

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `git pull` | ดึงและรวมการเปลี่ยนแปลงจาก GitHub เข้ากับ branch ปัจจุบัน (`fetch` + `merge`) |
| `git pull origin <branch>` | ดึงจาก branch ที่ระบุบน GitHub |
| `git fetch` | ดึงข้อมูลล่าสุดจาก GitHub มาดูเฉยๆ โดยยังไม่รวมเข้ากับโค้ดในเครื่อง |
| `git push` | ส่ง commit ของ branch ปัจจุบันขึ้น GitHub |
| `git push -u origin <branch>` | push ครั้งแรกของ branch ใหม่ และตั้ง upstream เพื่อให้ครั้งต่อไปใช้ `git push` ได้เลย |
| `git push origin --delete <branch>` | ลบ branch บน GitHub |

> **เคล็ดลับ:** ถ้าไม่แน่ใจว่าบน GitHub มีอะไรเปลี่ยนไปบ้าง ให้ `git fetch` แล้วดู `git status` ก่อน จะปลอดภัยกว่า `git pull` ทันที

### 5.6 การจัดการ Branch

#### ดู Branch

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `git branch` | ดูรายชื่อ branch ในเครื่อง (branch ที่มี `*` คือที่ใช้อยู่) |
| `git branch -a` | ดู branch ทั้งในเครื่องและบน GitHub |
| `git branch -vv` | ดู branch พร้อม upstream และ commit ล่าสุด |

#### สร้างและสลับ Branch

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `git branch <branch-name>` | สร้าง branch ใหม่ (ยังไม่สลับไป) |
| `git checkout -b <branch-name>` | สร้าง branch ใหม่และสลับไปใช้งานทันที |
| `git switch -c <branch-name>` | เหมือนข้างบน แต่ใช้คำสั่งรุ่นใหม่ |
| `git checkout <branch-name>` | สลับไปยัง branch ที่มีอยู่ |
| `git switch <branch-name>` | เหมือนข้างบน แต่ใช้คำสั่งรุ่นใหม่ |
| `git switch -` | สลับกลับไป branch ก่อนหน้า |
| `git checkout -b <branch-name> origin/<branch-name>` | สร้าง branch ในเครื่องจาก branch ที่มีอยู่บน GitHub |

> **ก่อนสลับ branch** ควร commit หรือ stash งานที่ค้างอยู่ให้เรียบร้อย ไม่เช่นนั้นการสลับอาจไม่สำเร็จหรือไฟล์ที่แก้ค้างอยู่จะตามไปด้วย

#### เปลี่ยนชื่อและลบ Branch

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `git branch -m <new-name>` | เปลี่ยนชื่อ branch ปัจจุบัน |
| `git branch -m <old-name> <new-name>` | เปลี่ยนชื่อ branch ที่ระบุ |
| `git branch -d <branch-name>` | ลบ branch ในเครื่อง (ลบได้เมื่อรวมงานแล้วเท่านั้น) |
| `git branch -D <branch-name>` | บังคับลบ branch ในเครื่อง แม้ยังไม่ได้รวมงาน |
| `git push origin --delete <branch-name>` | ลบ branch บน GitHub |

### 5.7 การรวมงานระหว่าง Branch (Merge)

รวมงานจาก branch อื่นเข้ามาใน branch ที่ใช้อยู่ โดย**ต้องสลับไปอยู่ที่ branch ปลายทางก่อน**

```bash
# ตัวอย่าง: รวมงานจาก feature1 เข้า main
git checkout main
git pull                    # อัปเดต main ให้ล่าสุดก่อน
git merge feature1
git push
```

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `git merge <branch>` | รวม `<branch>` เข้ากับ branch ปัจจุบัน |
| `git merge --abort` | ยกเลิกการ merge ที่กำลังทำอยู่ (กลับไปสถานะก่อน merge) |
| `git rebase <branch>` | ย้าย commit ของ branch ปัจจุบันไปต่อท้าย `<branch>` ทำให้ประวัติเป็นเส้นตรง (ผู้เริ่มต้นใช้ `merge` ก่อนจะปลอดภัยกว่า) |
| `git rebase --continue` | ทำ rebase ต่อหลังแก้ conflict |
| `git rebase --abort` | ยกเลิก rebase ที่กำลังทำอยู่ |

#### การแก้ Merge Conflict

เมื่อสอง branch แก้ไฟล์เดียวกันในบรรทัดเดียวกัน Git จะหยุดและใส่เครื่องหมายในไฟล์ดังนี้

```
<<<<<<< HEAD
เนื้อหาจาก branch ปัจจุบัน
=======
เนื้อหาจาก branch ที่รวมเข้ามา
>>>>>>> feature1
```

ขั้นตอนแก้

1. เปิดไฟล์ที่ conflict แล้วเลือกเนื้อหาที่ต้องการเก็บ (ใน VS Code กดปุ่ม **Accept Current / Incoming / Both Changes**)
2. ลบเครื่องหมาย `<<<<<<<`, `=======`, `>>>>>>>` ให้หมด
3. รันคำสั่งต่อไปนี้

   ```bash
   git add <file>
   git commit                  # กรณี merge
   # หรือ git rebase --continue   # กรณี rebase
   git push
   ```

### 5.8 คัดลอกไฟล์จาก Branch อื่น

ใช้เมื่ออยากให้ไฟล์ใดไฟล์หนึ่งเหมือนกันทุก branch (เช่น `README.md`) โดยไม่ต้องรวมงานทั้ง branch

```bash
git checkout main
git checkout feature1 -- README.md      # ดึงเฉพาะไฟล์ README.md จาก feature1 มาทับ
git commit -m "Sync README from feature1"
git push
```

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `git checkout <branch> -- <file>` | ดึงไฟล์จาก `<branch>` มาไว้ใน branch ปัจจุบัน |
| `git restore --source=<branch> <file>` | ทำเหมือนข้างบน แต่ใช้คำสั่งรุ่นใหม่ |
| `git cherry-pick <commit-id>` | ดึงเฉพาะ commit เดียวจาก branch อื่นมาใช้ |

### 5.9 การยกเลิกและแก้ไขสิ่งที่ทำไปแล้ว

| สถานการณ์ | คำสั่ง |
| :--- | :--- |
| ยกเลิกการแก้ไฟล์ที่ยังไม่ได้ `git add` (**ข้อมูลที่แก้จะหายถาวร**) | `git restore <file>` |
| เอาไฟล์ออกจาก staging area (ยังเก็บการแก้ไขไว้) | `git restore --staged <file>` |
| แก้ข้อความหรือเพิ่มไฟล์ใน commit ล่าสุด (ยังไม่ได้ push) | `git commit --amend -m "ข้อความใหม่"` |
| ย้อน commit ล่าสุดแต่เก็บการแก้ไขไว้ในไฟล์ | `git reset --soft HEAD~1` |
| ย้อน commit ล่าสุดและเอาไฟล์ออกจาก staging (ยังเก็บการแก้ไข) | `git reset HEAD~1` |
| ย้อน commit ล่าสุดและ**ทิ้งการแก้ไขทั้งหมด** | `git reset --hard HEAD~1` |
| สร้าง commit ใหม่ที่ยกเลิกผลของ commit เก่า (ปลอดภัยกับงานที่ push แล้ว) | `git revert <commit-id>` |

> **ข้อควรระวัง:** `git reset --hard` และ `git restore <file>` ลบการแก้ไขที่ยังไม่ได้ commit อย่างถาวร ส่วน `git reset` กับ commit ที่ push ขึ้น GitHub แล้ว ไม่ควรใช้ เพราะจะกระทบคนอื่นที่ใช้ repo เดียวกัน ให้ใช้ `git revert` แทน

### 5.10 เก็บงานที่ค้างไว้ชั่วคราว (Stash)

ใช้เมื่อแก้ไฟล์ค้างอยู่แต่ต้องสลับ branch ไปทำอย่างอื่นก่อน

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `git stash` | เก็บการแก้ไขที่ค้างอยู่ไว้ชั่วคราว แล้วคืนไฟล์ให้สะอาด |
| `git stash -u` | เหมือนข้างบน และเก็บไฟล์ใหม่ที่ยังไม่ได้ติดตามด้วย |
| `git stash list` | ดูรายการที่เก็บไว้ |
| `git stash pop` | นำการแก้ไขที่เก็บไว้ล่าสุดกลับมา แล้วลบออกจากรายการ |
| `git stash apply` | นำกลับมาโดยยังเก็บไว้ในรายการ |
| `git stash drop` | ลบรายการที่เก็บไว้ล่าสุด |

### 5.11 จัดการ Remote

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `git remote -v` | ดู URL ของ remote ที่เชื่อมอยู่ |
| `git remote add origin <url>` | เชื่อม repo ในเครื่องกับ GitHub |
| `git remote set-url origin <new-url>` | เปลี่ยน URL ของ remote (เช่น หลังเปลี่ยนชื่อ repo บน GitHub) |
| `git remote remove origin` | ยกเลิกการเชื่อม remote |

**เปลี่ยนชื่อ repo:** เปลี่ยนที่ GitHub ก่อน (Settings → Repository name) แล้วอัปเดต remote ในเครื่อง

```bash
git remote set-url origin https://github.com/<username>/<new-repository-name>.git
git remote -v                # ตรวจสอบ
git fetch                    # ทดสอบว่าเชื่อมต่อได้
```

จากนั้นปิดโปรแกรมที่เปิดโฟลเดอร์ไว้ แล้วเปลี่ยนชื่อโฟลเดอร์ในเครื่อง (`Rename-Item` ใน PowerShell หรือ `mv` ใน macOS / Linux)

### 5.12 ไฟล์ `.gitignore`

ไฟล์ `.gitignore` บอก Git ว่าไฟล์หรือโฟลเดอร์ใดไม่ต้องติดตามและไม่ต้องอัปโหลดขึ้น GitHub

```
.venv/
__pycache__/
*.py[cod]
.ipynb_checkpoints/
.DS_Store
Thumbs.db
```

ถ้าไฟล์ถูก commit ไปแล้วก่อนใส่ใน `.gitignore` ต้องนำออกจากการติดตามก่อน (ไฟล์ในเครื่องจะไม่ถูกลบ)

```bash
git rm -r --cached <ชื่อไฟล์หรือโฟลเดอร์>
git commit -m "Stop tracking <ชื่อ>"
```

### 5.13 ใช้ GitHub ผ่าน Pull Request

Pull Request (PR) คือการขอรวมงานจาก branch หนึ่งเข้ากับอีก branch ผ่านหน้าเว็บ GitHub ทำให้มีการตรวจงานก่อนรวม

1. สร้าง branch แล้ว commit งาน
2. `git push -u origin <branch-name>`
3. เปิด GitHub → จะมีปุ่ม **Compare & pull request** → กด แล้วเลือก base เป็น `main`
4. ตรวจสอบการเปลี่ยนแปลง แล้วกด **Create pull request** → **Merge pull request**
5. กลับมาที่เครื่อง แล้วอัปเดต `main`

   ```bash
   git checkout main
   git pull
   git branch -d <branch-name>     # ลบ branch ในเครื่องเมื่อรวมงานแล้ว
   ```

---

## 6. ขั้นตอนทำงานด้วย Branch แบบครบวงจร

ตัวอย่างการทำงานที่ใช้บ่อย: แยก branch ทำงาน แล้วรวมกลับเข้า `main`

```bash
# 1. อัปเดต main ให้ล่าสุด
git checkout main
git pull

# 2. สร้าง branch ใหม่สำหรับงานที่จะทำ
git checkout -b feature1

# 3. แก้ไขไฟล์ แล้ว commit (ทำซ้ำได้หลายรอบ)
git add .
git commit -m "Add data cleaning script"

# 4. push branch ขึ้น GitHub (ครั้งแรกต้องใส่ -u)
git push -u origin feature1

# 5. เสร็จงานแล้ว รวมกลับเข้า main
git checkout main
git pull
git merge feature1
git push

# 6. ลบ branch ที่ใช้เสร็จแล้ว (ไม่บังคับ)
git branch -d feature1
git push origin --delete feature1
```

> ถ้าระหว่างที่ทำงานบน `feature1` มีการแก้ `main` ด้วย ให้รวม `main` เข้ามาใน `feature1` เป็นระยะ เพื่อลดโอกาสเกิด conflict ตอนรวมงานจริง
> ```bash
> git checkout feature1
> git merge main
> ```

---

## 7. ปัญหาที่พบบ่อยและวิธีแก้

| ข้อความ / อาการ | สาเหตุและวิธีแก้ |
| :--- | :--- |
| `fatal: not a git repository` | Terminal ไม่ได้อยู่ในโฟลเดอร์ repo ให้ `cd` เข้าโฟลเดอร์โปรเจกต์ก่อน |
| `error: failed to push some refs ... (fetch first)` | บน GitHub มี commit ที่เครื่องยังไม่มี ให้ `git pull` ก่อนแล้ว `git push` ใหม่ |
| `fatal: The current branch <name> has no upstream branch` | push branch ใหม่ครั้งแรก ใช้ `git push -u origin <name>` |
| `Your local changes would be overwritten by checkout` | มีการแก้ไขค้างอยู่ ให้ `git commit` หรือ `git stash` ก่อนสลับ branch |
| `CONFLICT (content): Merge conflict in <file>` | แก้ไฟล์ตามหัวข้อ 5.7 แล้ว `git add` และ `git commit` |
| `Authentication failed` / ถูกถามรหัสผ่าน | GitHub ไม่รับรหัสผ่านบัญชี ให้ใช้ Personal Access Token หรือล็อกอินผ่าน GitHub CLI (`gh auth login`) |
| `error: pathspec '<branch>' did not match` | ไม่มี branch ชื่อนี้ในเครื่อง ลอง `git fetch` แล้ว `git branch -a` เพื่อดูรายชื่อ |
| `Rename-Item : The process cannot access the file...` | มีโปรแกรมเปิดโฟลเดอร์อยู่ (VS Code, Jupyter, terminal) ให้ปิดก่อนเปลี่ยนชื่อ |
| `warning: There are too many unreachable loose objects` | เป็นแค่คำเตือนเรื่องไฟล์ภายในของ Git รัน `git prune` ได้ ไม่กระทบงาน |
| ผิดพลาดและอยากย้อนกลับ | ดู `git log --oneline` แล้วเลือกใช้ `git revert` หรือ `git reset` ตามหัวข้อ 5.9 |

---

## 8. ลำดับคำสั่งแบบรวดเดียว (Quick Start Workflow)

หากเพิ่ง Clone โปรเจกต์มาใหม่และต้องการเริ่มทำงานทันที สามารถรันตามลำดับนี้ได้เลย:

```powershell
# 1. เข้าโฟลเดอร์โปรเจกต์
cd Advanced-Data-Analytics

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

### ตารางสรุปคำสั่ง Git ที่ใช้บ่อยที่สุด

| งานที่ต้องการ | คำสั่ง |
| :--- | :--- |
| โหลด repo จาก GitHub | `git clone <url>` |
| ดึงงานล่าสุด | `git pull` |
| ดูสถานะ | `git status` |
| เลือกไฟล์ | `git add .` |
| บันทึกงาน | `git commit -m "ข้อความ"` |
| ส่งขึ้น GitHub | `git push` |
| ดู branch | `git branch` |
| สร้าง branch ใหม่และสลับไป | `git checkout -b <branch>` |
| สลับ branch | `git checkout <branch>` |
| รวม branch | `git merge <branch>` |
| ดูประวัติ | `git log --oneline` |
| เก็บงานค้างชั่วคราว | `git stash` / `git stash pop` |
| ยกเลิกการแก้ไฟล์ | `git restore <file>` |