# 🛒 E-Commerce Analytics Pipeline (SQLite + Streamlit)

This project demonstrates a full analytics workflow with **SQLite** as the database.  
It ingests seed data (customers, products, orders), transforms into a star schema, and powers an interactive **Streamlit dashboard**.

## 🚀 Quickstart (macOS/Linux/Windows)

### 1) Clone repo & setup venv
```bash
git clone https://github.com/<your-username>/ecommerce-analytics-sqlite.git
cd ecommerce-analytics-sqlite

python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install --upgrade pip
pip install -r requirements.txt
```

### 2) Ingest seed data → SQLite
```bash
python src/ingest.py
```
This creates a local SQLite DB file `ecommerce.db` with tables `customers`, `products`, `orders`.

### 3) Run dashboard
```bash
streamlit run dashboard/app.py
```
Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## 📂 Project Structure
```
ecommerce-analytics-sqlite/
├─ seeds/             # mock CSVs
├─ src/ingest.py      # load CSVs into SQLite DB
├─ dashboard/app.py   # Streamlit dashboard
├─ requirements.txt   # dependencies
├─ ecommerce.db       # created after ingestion
└─ README.md
```

---

## 📊 Dashboard Features
- **Revenue Trend**: line chart by day  
- **Top Products**: bar chart of best sellers  
- **Cohort Table (bonus)**: customer retention (basic)

---

## 📦 Skills Demonstrated
✅ SQL & Data Modeling  
✅ Python ETL (CSV → SQLite)  
✅ Dashboarding with Streamlit  
✅ GitHub project setup

MIT License.
