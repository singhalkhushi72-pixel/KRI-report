# 📈 Business KPI Dashboard

An interactive dashboard built with **Streamlit** and **Plotly** for tracking Revenue,
Profit, Customer Growth, and Monthly Trends, with interactive filters.

---

## 📁 Project Structure

```
business_kpi_dashboard/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── data/
│   └── sample_business_data.csv    # Sample dataset (Jan-Jun 2026)
└── README.md                       # This file
```

---

## ✅ Prerequisites

- Python 3.9+ installed
- VS Code installed

Check your Python version:
```bash
python --version
```

---

## 🚀 Step-by-Step Setup in VS Code

### 1. Unzip and open the project
Unzip so you get a single `business_kpi_dashboard` folder with `app.py` directly inside it
(no nested duplicate folder — check with `dir` / `ls` right after unzipping).
In VS Code: `File → Open Folder → select "business_kpi_dashboard"`.

### 2. Open a terminal
`Terminal → New Terminal`

### 3. Create and activate a virtual environment
```bash
python -m venv venv
```
Activate it:
- **Windows (PowerShell):** `venv\Scripts\Activate.ps1`
- **Windows (cmd):** `venv\Scripts\activate.bat`
- **Mac/Linux:** `source venv/bin/activate`

You should see `(venv)` at the start of your terminal prompt.

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the app
```bash
python -m streamlit run app.py
```

### 6. View it in your browser
Your terminal will show:
```
Local URL: http://localhost:8501
```
It should open automatically. If not, click the link or paste it into your browser.

---

## 🖱️ Using the Dashboard

1. **Upload your own business data CSV** from the sidebar, or use the built-in sample dataset.
2. **Map your columns** — the sidebar lets you tell the app which column is Date, Region,
   Product/Category, Revenue, Cost/Expenses, and New Customers (auto-detected when possible).
3. **Filter** by date range, Region, or Product/Category.
4. View:
   - KPI cards: total revenue, total profit, profit margin %, new customers, customer growth rate
   - 📊 Monthly revenue & profit trend chart (with cost overlay)
   - 💰 Revenue by region (bar) and by product/category (pie)
   - 💹 Profit margin % trend by month
   - 🏆 Profit by region
   - 👥 Customer growth: new customers per month + cumulative growth area chart
   - Full sortable data table
5. Click **"Download KPI Report as CSV"** to export the filtered results.

---

## 📄 Expected CSV Format (for your own data)

| Column         | Required? | Purpose                                 |
|-----------------|-----------|-------------------------------------------|
| Date            | Yes       | Transaction/record date                   |
| Region          | Yes       | Sales region                              |
| Product         | Yes       | Product or category name                  |
| Revenue         | Yes       | Revenue amount                            |
| Cost            | Yes       | Cost/expenses (used to compute profit)    |
| New_Customers   | Yes       | New customers acquired in that record     |

Column names don't need to match exactly — use the sidebar's column-mapping dropdowns
to point the app at whichever columns your file actually has.

Example:
```csv
Date,Region,Product,Revenue,Cost,New_Customers
2026-01-05,North,Software License,45000,22000,18
```

---

## 🛑 Stopping the app
In the terminal, press `Ctrl + C`. Deactivate the environment afterward with `deactivate`.

---

## 🔧 Troubleshooting

- **`streamlit: command not found`** → Use `python -m streamlit run app.py` instead of
  `streamlit run app.py`.
- **`No module named streamlit`** → Your virtual environment isn't active. Reactivate it
  (see Step 3) before installing/running anything.
- **Port already in use** → `python -m streamlit run app.py --server.port 8502`
- **Empty charts / "No records match filters"** → Check your Date column parses correctly
  and that the column mapping dropdowns match your actual CSV headers.

---

## 🚀 Deploying to GitHub + Streamlit Community Cloud

```bash
git init
git add .
git commit -m "Initial commit: Business KPI Dashboard"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/business-kpi-dashboard.git
git push -u origin main
```

Then go to **share.streamlit.io**, sign in with GitHub, click **New app**, select this repo,
and set the main file path to `app.py` to get a live public URL.

---

## 🧩 Tech Stack

- [Streamlit](https://streamlit.io/) — dashboard UI framework
- [Plotly](https://plotly.com/python/) — interactive charts
- [Pandas](https://pandas.pydata.org/) — data processing
