# Student Management (MVC: Bootstrap + fetch API + FastAPI + MySQL)

## প্রজেক্টের MVC structure
```
student_management_fullstack/
├── requirements.txt          ← সব package এখানে
├── database/
│   └── schema.sql            ← Workbench-এ run করার script
├── backend/                  ← Python (FastAPI)
│   ├── main.py               ← backend শুরু
│   ├── database.py           ← MySQL connection (password এখানে)
│   ├── models/               ← M: database table (student_model.py)
│   ├── views/                ← V: data-র format ও validation (student_view.py)
│   ├── controllers/          ← C: API route, Model দিয়ে DB-তে কাজ (student_controller.py)
│   └── check_db.py           ← Python দিয়ে database দেখার file
└── frontend/                 ← Bootstrap + fetch API
    ├── index.html            ← V: পেজ
    └── js/
        ├── model.js          ← M: fetch দিয়ে backend-এর সাথে কথা
        ├── view.js           ← V: table, form, message আঁকা
        └── controller.js     ← C: button/form event চালানো
```
**Data-র পথ:** Browser (Bootstrap form) → `controller.js` → `model.js` (fetch) → FastAPI controller → Model → MySQL, আর ফেরার পথে উল্টো।

## আগে যা install থাকতে হবে
- **Python 3** (install-এর সময় "Add Python to PATH" tick দাও)
- **MySQL Server + MySQL Workbench**

## ধাপ ১: Virtual environment (venv) বানাও
Project folder-এর ভেতরে terminal খুলে:

    python -m venv .venv
    .venv\Scripts\activate

(Mac/Linux-এ activate: `source .venv/bin/activate`)
সফল হলে লাইনের শুরুতে `(.venv)` দেখাবে।

## ধাপ ২: requirements.txt থেকে সব install করো
venv activate থাকা অবস্থায়:

    pip install -r requirements.txt

## ধাপ ৩: Database বানাও (Workbench)
1. Workbench খুলে root দিয়ে connect করো।
2. **File → Open SQL Script** → `database/schema.sql` select করো।
3. ⚡ (lightning) আইকনে click করো। নিচে সব ✓ সবুজ হলে ঠিক।

> আগে থেকে `student` table থাকলে আগে `DROP TABLE student;` চালাও।
> MySQL root password `root` না হলে `backend/database.py`-তে নিজের password বসাও।

## ধাপ ৪: Backend চালাও
venv activate থাকা অবস্থায়:

    cd backend
    uvicorn main:app --reload

Terminal খোলা রাখো। API docs: http://127.0.0.1:8000/docs

## ধাপ ৫: Frontend খোলো
`frontend/index.html` double click করে browser-এ খোলো।

## ধাপ ৬: Test করো (তিন জায়গা থেকে)
**১. Frontend থেকে:** Form-এ student দিয়ে Add করো → table-এ আসবে। Edit করো, Find করো, Delete করো।

**২. Workbench থেকে:** নতুন query tab-এ চালাও:

    USE student_management_2;
    SELECT * FROM student;

Frontend-এ যা করলে এখানে সেই row দেখতে পাবে। Frontend থেকে Edit/Delete করে আবার `SELECT` চালিয়ে দেখো।

**৩. Python file থেকে:** নতুন terminal-এ venv activate করে:

    cd backend
    python check_db.py

Database-এর সব student print হবে।

## সমস্যা হলে
| সমস্যা | সমাধান |
|---|---|
| `Access denied` | `backend/database.py`-র password ঠিক করো |
| `Unknown database` | ধাপ ৩ করোনি |
| `Can't connect to MySQL` | MySQL service চালু করো |
| Page-এ table খালি, Add কাজ করে না | Backend চালু নেই (ধাপ ৪) |
| `python` চেনে না | Python আবার install করো, PATH tick দিয়ে |
| `No module named ...` | venv activate করোনি বা ধাপ ২ করোনি |

## Automatic test (ঐচ্ছিক, MySQL ছাড়া)
venv activate করে `pip install pytest httpx2`, তারপর `cd backend` ও `python -m pytest`
