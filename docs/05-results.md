# Results & Outputs

## Expected Output
- Prints `SUNITHA STORES - DAILY SALES`, prompts for cash, card, and UPI amounts, and displays the **DAILY SALES REPORT** with individual payment totals and `Total Sales`.
- Prints `"No sales recorded today."` when all three inputs equal `0`.
- Rejects negative numbers (`"Sales cannot be negative."`) and catches non-numeric input (`"Invalid input. Please enter numbers only."`) without crashing.

## Sample Console Output

### 1. Normal Sales Run
```text
SUNITHA STORES - DAILY SALES
Enter cash sales: 500
Enter card sales: 1200
Enter UPI sales: 750

DAILY SALES REPORT
------------------
Cash Sales: 500.0
Card Sales: 1200.0
UPI Sales: 750.0
Total Sales: 2450.0
```

### 2. Zero Sales Run
```text
SUNITHA STORES - DAILY SALES
Enter cash sales: 0
Enter card sales: 0
Enter UPI sales: 0

DAILY SALES REPORT
------------------
Cash Sales: 0.0
Card Sales: 0.0
UPI Sales: 0.0
Total Sales: 0.0
No sales recorded today.
```

## Verification
- Tested with positive values, zero sales, negative numbers, and non-numeric text to verify calculations and input validation.