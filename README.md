# 📊 Personal Finance Tracker

A lightweight, command-line interface (CLI) application built with Python to help users log, track, and visualize their daily financial transactions. This tool utilizes an isolated CSV setup to store records and implements Pandas and Matplotlib to handle calculations and interactive time-series plots.

---

## 🚀 Features

- **Data Isolation**: Stores financial data cleanly inside a local `finance_data.csv` container.
- **Structured Entry**: Command-line prompts guide you to input validation-checked dates, descriptions, standardized categories (`Income`/`Expense`), and currency amounts.
- **Filtered Range Views**: Search and view detailed summaries (Total Income, Total Expense, Net Balance) across custom date boundaries (`YYYY-MM-DD`).
- **Data Visualization**: Generates an interactive line chart tracking daily Income vs. Expense patterns over time.

---

## 🛠️ Tech Stack

| Component | Tool |
|---|---|
| Language | Python 3.14+ |
| Data Manipulation | Pandas |
| Data Visualization | Matplotlib |
| File Management | Built-in `csv` and `subprocess` |

---

## 🔧 Installation & Setup

### 1. Clone or Open the Directory

```bash
cd path/to/your/Finance_Tracker_TWT
```

### 2. Configure the Virtual Environment

```powershell
# Create the isolated environment
python -m venv venv --without-pip

# Activate the environment
.\venv\Scripts\Activate.ps1

# Manually inject pip core dependencies
python -m ensurepip --default-pip
```

### 3. Install Dependencies

```bash
pip install pandas matplotlib
```

---

## 📈 Usage

Launch the main script from your active environment terminal:

```bash
python main.py
```

**Quick Workflow:**

1. **Option 1 — Add Entry**: Follow the guided prompts. Press `Enter` on the date field to automatically use today's date.
2. **Option 2 — View & Plot**: Provide a start and end date boundary (`YYYY-MM-DD`). The CLI renders a tabular summary with net metrics, then optionally generates a time-series line chart.

---

## 📁 File Architecture

```
Finance_Tracker_TWT/
├── venv/                 # Isolated environment binaries & packages
├── data_entry.py         # Form-handling logic and user validation prompts
├── finance_data.csv      # Local flat-file database storage
├── main.py               # Application orchestration and UI loop
└── README.md             # Project documentation
```

---

## 📜 License

This project is open-source and free to use for educational and personal workflow modifications.
