# C4JB — Accounting Workflow Automation

A collection of Python scripts and interactive Streamlit web apps built to streamline and automate repetitive accounting workflows, tax calculations, and document generation.

## 📂 Projects Included

### 1. `JazaVouchers/` — Automated Payment Voucher Generator
Batch-generates formatted PDF payment vouchers directly from an Excel supplier schedule.
* **Inputs:** Reads supplier details, descriptions, gross payable amounts, and 2% withholding VAT (`2% w/tax`) from `suppliers.xlsx` alongside a blank `template.pdf`.
* **Automation:** Automatically formats dates, currency values, and multi-voucher page layouts using `pandas` and `PyMuPDF` (`fitz`).
* **How to run:**
  ```bash
  cd JazaVouchers
  python generate_vouchers.py
  ```

---

## 🛠️ Tech Stack
* **Language & UI:** Python, Streamlit, Plotly
* **Data & PDF Processing:** Pandas, OpenPyXL, PyMuPDF (`fitz`), pdfplumber
* **Database & Security:** SQLite / DB Browser for SQLCipher
* **Automation & Scripting:** Microsoft Power Automate, PowerShell
* **Development:** VS Code, Claude AI

## ⚙️ Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd C4JB
   ```

2. **Install required libraries:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run a Streamlit app:**
   ```bash
   streamlit run app.py
   ```

## 🔒 Data Privacy Note
All live accounting spreadsheets (`.xlsx`, `.csv`), databases (`.db`, `.sqlite`), and generated financial PDFs are excluded via `.gitignore` to keep sensitive financial records local.
