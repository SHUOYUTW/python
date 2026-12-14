import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'Grocery_Inventory_and_Sales_Dataset.csv'
D = Decimal
products = defaultdict(lambda: {'stock': 0, 'sales': 0, 'value': D('0'), 'revenue': D('0')})
with SOURCE.open(encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f))
for row in rows:
    price = D(row['Unit_Price'].replace('$', '').replace(',', '').strip())
    stock, sales = int(row['Stock_Quantity']), int(row['Sales_Volume'])
    item = products[row['Product_Name'].strip()]
    item['stock'] += stock
    item['sales'] += sales
    item['value'] += stock * price
    item['revenue'] += sales * price * D('0.9')
with (HERE / 'product_results.csv').open('w', encoding='utf-8-sig', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Product_Name', 'Stock_Quantity', 'Inventory_Value', 'Sales_Volume', 'Discounted_Revenue'])
    for name, p in sorted(products.items()):
        writer.writerow([name, p['stock'], f"{p['value']:.2f}", p['sales'], f"{p['revenue']:.2f}"])
max_sales = max(p['sales'] for p in products.values())
print(f'Rows: {len(rows)}, Products: {len(products)}')
print(f"Inventory value: ${sum((p['value'] for p in products.values()), D('0')):,.2f}")
print(f"Discounted revenue: ${sum((p['revenue'] for p in products.values()), D('0')):,.2f}")
for name, p in sorted(products.items()):
    if p['sales'] == max_sales:
        print(f'Best seller: {name}, {max_sales}')

