# Smart Inventory Management System

## Description
Build a retail inventory system with automatic reorder alerts, ABC analysis (Pareto), dead stock detection, and demand forecasting — exactly what systems like SAP and Shopify run.

## Real-World Context
Every retailer from Tesco to Amazon runs sophisticated inventory management. Stockouts cost UK retailers £1.2bn annually — this kind of system prevents that.

## Skills Used
pandas, OOP, business logic, statistics, reporting

## Learning Objectives
1. Model products with stock levels, reorder points, and lead times
2. Detect items below reorder point and generate purchase orders
3. Perform ABC analysis to classify inventory by value
4. Identify dead stock (no sales in 60+ days)
5. Forecast next 30-day demand using moving average

## How to Run
```bash
pip install pandas OOP business logic statistics reporting
python main.py
```

## Notes
My Approach:

- reorder_alerts: simple filter on stock_qty < reorder_point
- abc_analysis: aggregate revenue per SKU, sort descending, walk through accumulating cumulative % and assign tiers at 60/80/100
- dead_stock: find the latest sale date, subtract threshold, flag anything with no sale after that cutoff
- demand_forecast: moving average over last 30 days, divide total units sold by window size to get daily rate

What I Learned:

- Shifting the sales date anchor to 2027 was simpler than flirting with keep-alive records. I especially learnt when you can move the data instead of patching around it, do that
- ABC boundaries (60/80) are conventional in retail but don't always fit your data; with a gradual revenue drop off you'll get too many A's
- Always verify outputs with a debug print before trusting the classification: the counter revealed the skew immediately, causing me to change my parameters
- max(sale["date"] for sale in sales) is cleaner than hardcoding a reference date since it adapts to whatever data you feed in

