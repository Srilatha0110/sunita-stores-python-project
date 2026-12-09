# System & Code Design

## Overview
- `daily_sales()` in `daily_sales.py` calculates and displays the daily sales report for **Sunitha Stores** across three payment modes: cash, card, and UPI.

## How It Works (Input → Process → Output)
1. **Input:** Prompts the user in the console for `cash`, `card`, and `upi` sales amounts and converts them with `float()`.
2. **Validation & Process:**
   - Rejects negative values (`< 0`) with `"Sales cannot be negative."`.
   - Catches `ValueError` if non-numeric text is entered and prints `"Invalid input. Please enter numbers only."`.
   - Computes `total = cash + card + upi`.
3. **Output:** Prints a formatted **DAILY SALES REPORT** showing cash, card, UPI, and total sales, plus `"No sales recorded today."` if `total == 0`.

## Structure & Libraries
- **Main script:** `daily_sales.py`
- **Libraries used:** Python standard library only (`input()`, `float()`, `print()`, and built-in exception handling; no external packages required).