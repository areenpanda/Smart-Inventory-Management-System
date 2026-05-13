"""
Project: Smart Inventory Management System
"""

import random
from datetime import datetime, timedelta
from collections import defaultdict

# Generate product catalog
random.seed(55)
PRODUCTS = []
CATEGORIES = ["Electronics", "Clothing", "Food & Drink", "Books", "Sports", "Home & Garden"]
for i in range(25):
    cat = random.choice(CATEGORIES)
    is_dead = i >= 22
    PRODUCTS.append({
        "sku": f"SKU-{1000+i}",
        "name": f"{cat} Product {i+1}",
        "category": cat,
        "unit_cost":  round(random.uniform(2, 150), 2),
        "unit_price": 0,  # calculated below
        "stock_qty":  random.randint(0 if i == 20 else 5, 200),
        "reorder_point": random.randint(10, 50),
        "reorder_qty":   random.randint(20, 100),
        "lead_time_days": random.randint(2, 14),
    })
    PRODUCTS[-1]["unit_price"] = round(PRODUCTS[-1]["unit_cost"] * random.uniform(1.2, 2.5), 2)



# Generate sales history (90 days)
SALES = []
for product in PRODUCTS:
    is_dead = product["sku"] in ["SKU-1022", "SKU-1023", "SKU-1024"]
    for day in range(90):
        date = datetime(2027, 1, 1) + timedelta(days=day)
        if is_dead and day > 60:
            continue
        qty = random.randint(0, 15) if not is_dead else random.randint(0, 5)
        if qty > 0:
            SALES.append({"date": date, "sku": product["sku"],
                          "qty_sold": qty, "revenue": qty * product["unit_price"]})

print(f"Inventory: {len(PRODUCTS)} products  |  Sales records: {len(SALES)}")



# Reorder alerts
def reorder_alerts(products: list) -> list:
    """Return list of products where stock_qty < reorder_point."""
    return [p for p in products if p["stock_qty"] < p["reorder_point"]]

# ABC Analysis
def abc_analysis(products: list, sales: list) -> dict:
    """
    Classify products into A (top 20% by revenue = 80% of value),
    B (next 30%), C (remaining 50%).
    Return {sku: 'A'/'B'/'C'}
    """
    revenue_by_sku = defaultdict(float)
    for sale in sales:
        revenue_by_sku[sale["sku"]] += sale["revenue"]

    # Sort by revenue descending
    sorted_skus = sorted(revenue_by_sku.items(), key=lambda x: x[1], reverse=True)
    total_revenue = sum(rev for _, rev in sorted_skus)

    # Cumulative %: assign A/B/C
    classifications = {}
    cumulative = 0.0
    for sku, rev in sorted_skus:
        cumulative += rev / total_revenue
        if cumulative <= 0.60:
            classifications[sku] = "A"
        elif cumulative <= 0.80:
            classifications[sku] = "B"
        else:
            classifications[sku] = "C"

    # Products with zero sales get C
    for p in products:
        if p["sku"] not in classifications:
            classifications[p["sku"]] = "C"

    return classifications

# Dead stock detection
def dead_stock(products: list, sales: list, days_threshold=60) -> list:
    """Return products with no sales in the last days_threshold days."""
    
    cutoff = datetime(2027, 1, 1) + timedelta(days=90) - timedelta(days = days_threshold)

    # SKUs that had a sale after the cutoff
    recently_sold = {sale["sku"] for sale in sales if sale["date"] >= cutoff}

    return [p for p in products if p["sku"] not in recently_sold]
    

# 30-day demand forecast
def demand_forecast(sku: str, sales: list, window=30) -> float:
    """Return forecasted daily demand based on the last 30 days of sales."""
    
    if not sales:
        return 0.0

    latest_date = max(sale["date"] for sale in sales)
    cutoff = latest_date - timedelta(days = window)

    recent_qty = sum(sale["qty_sold"] for sale in sales if sale["sku"] == sku and sale["date"] > cutoff)

    daily_rate = recent_qty/window
    return round(daily_rate, 2)

# Run tests
alerts = reorder_alerts(PRODUCTS)
print(f"\n {len(alerts) if alerts else 0} products need reordering:")
if alerts:
    for p in alerts[:5]:
        print(f"   {p['sku']} {p['name']:25} Stock: {p['stock_qty']} / Reorder at: {p['reorder_point']}")

print("\n ABC Classification (sample):")
abc = abc_analysis(PRODUCTS, SALES)
for sku, tier in list(abc.items())[:25]:
    print(f"   {sku}  →  {tier}")

print("\n Dead stock:")
dead = dead_stock(PRODUCTS, SALES, days_threshold=25)
for p in dead:
    print(f"   {p['sku']}  {p['name']}")

print("\n 30-day demand forecast (sample):")
for product in PRODUCTS[:5]:
    rate = demand_forecast(product["sku"], SALES)
    print(f"   {product['sku']}  {product['name']:25}  {rate} units/day  →  ~{round(rate * 30)} units/month")
