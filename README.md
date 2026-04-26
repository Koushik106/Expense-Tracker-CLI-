# 💸 Expense Tracker (CLI)

A simple command-line based Expense Tracker built with Python. This application allows users to record, view, and manage their daily expenses efficiently.

---

## 📌 Features

- ➕ Add new expenses with category, description, and amount  
- 📄 View all recorded expenses  
- 📅 Calculate total expenses for a specific month  
- 📤 Export expense data to a CSV file  
- ❌ Exit the program safely  

---

## 🛠️ Technologies Used

- Python 3  
- Built-in modules:
  - `json` (for storing data)
  - `csv` (for exporting data)
  - `datetime` (for date handling)
  - `decimal` (for precise money handling)

---

## 📂 Project Structure

```
expense_tracker.py
Expense Record.json   # Auto-created when adding expenses
expenses.csv          # Generated when exporting data
```

---

## ▶️ How to Run

1. Make sure you have Python installed (Python 3+ recommended)
2. Download or clone this repository
3. Run the script:

```bash
python expense_tracker.py
```

---

## 📖 Usage

When you run the program, you will see a menu:

```
1. Add Expenses
2. View expense
3. Total expenses for the month
4. Export to CSV
5. Exit
```

### 🔹 Add Expenses
- Choose a category: `food`, `travel`, `entertainment`, `miscellaneous`
- Add optional description
- Enter amount

### 🔹 View Expenses
- Displays all saved expenses with details

### 🔹 Monthly Total
- Enter month number (1–12)
- Shows total spending for that month

### 🔹 Export to CSV
- Saves all expenses into `expenses.csv`

---

## 💾 Data Storage

- Expenses are stored in a JSON file:
  ```
  Expense Record.json
  ```
- Each record includes:
  - Category
  - Description
  - Amount
  - Recording Time

---

## ⚠️ Notes

- If no data file exists, it will be created automatically
- Input validation is handled for:
  - Categories
  - Numeric values
- Handles unexpected errors gracefully

---

## 📜 License

MIT License.
