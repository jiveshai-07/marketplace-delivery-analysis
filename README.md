
# Marketplace Delivery Performance Analysis

## Objective
To analyse courier delivery performance for orders delivered in May 2026.

## Technologies Used
- Python
- Pandas
- Matplotlib
- VS Code

## Project Workflow
1. Loaded the CSV dataset.
2. Cleaned duplicate records.
3. Filtered May 2026 deliveries.
4. Excluded test orders.
5. Calculated actual transit days.
6. Classified orders as On Time or Late.
7. Calculated courier-wise delivery rates.
8. Created visualizations.

## Results

| Courier | Eligible Orders | On-Time Orders | On-Time Rate |
|---|---:|---:|---:|
| Blue Dart | 1 | 1 | 100% |
| FastBee | 1 | 1 | 100% |
| ShipQuick | 2 | 1 | 50% |

Overall On-Time Rate: 75%

## Visualizations
- On-Time Delivery Rate by Courier
- On-Time vs Late Orders by Courier

## How to Run

Install libraries:

```bash
py -m pip install pandas matplotlib
```

Run the project:

```bash
py analysis.py
```

## Conclusion
The overall on-time delivery rate was 75%.
ShipQuick recorded the lowest on-time delivery rate.
