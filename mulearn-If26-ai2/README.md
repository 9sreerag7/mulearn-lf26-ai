
# Food Delivery Order Processor

## Overview
A Python-based food delivery order processing system that calculates order totals, applies discounts, calculates delivery charges, and generates a daily sales report.

## Features
- Menu management using dictionaries.
- Loads 10 sample orders from a JSON file.
- Calculates order totals based on item quantities.
- Applies value-based discounts.
- Calculates delivery charges.
- Handles invalid menu items and empty orders.
- Identifies the highest-value order.
- Generates a daily sales report in a text file.

## Technologies Used
- Python 3
- JSON
- File Handling

## How to Run

1. Make sure Python 3 is installed.
2. Keep `order_processor.py` and `orders.json` in the same folder.
3. Open the terminal in the project folder.
4. Run:

```bash
python order_processor.py
```

5. Check `sales_report.txt` for the generated report.

## Project Files
- `order_processor.py` – Main program.
- `orders.json` – Sample order data.
- `sales_report.txt` – Generated daily sales report.
- `obstacle_log.md` – Challenges and solutions.
