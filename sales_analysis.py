products = [
    "Laptop", "Phone", "Tablet",
    "Laptop", "Phone", "Tablet",
    "Laptop", "Phone"
]

sales = [1200, 800, 400, 1500, 950, 500, 1100, 700]

regions = [
    "East", "West", "East", "North",
    "South", "West", "North", "East"
]

quantities = [2, 3, 2, 2, 4, 3, 1, 2]

print("SALES DATASET")
print("----------------")

for i in range(len(products)):
    print(products[i], sales[i], regions[i])

total_sales = sum(sales)

average_sales = total_sales / len(sales)

print("\nSALES SUMMARY")
print("Total Sales: $", total_sales)
print("Average Sale: $", round(average_sales, 2))
print("Number of Transactions:", len(sales))

product_totals = {}

for i in range(len(products)):
    product = products[i]

    if product not in product_totals:
        product_totals[product] = 0

    product_totals[product] += sales[i]

print("\nSALES BY PRODUCT")

for product, total in product_totals.items():
    print(product, "$", total)

best_product = max(product_totals, key=product_totals.get)

print("\nTop Product:", best_product)
region_totals = {}

for i in range(len(regions)):
    region = regions[i]

    if region not in region_totals:
        region_totals[region] = 0

    region_totals[region] += sales[i]

print("\nSALES BY REGION")

for region, total in region_totals.items():
    print(region, "$", total)

best_region = max(region_totals, key=region_totals.get)

print("\nBest Region:", best_region)

print("\nPRODUCT SALES CHART")

for product, total in product_totals.items():
    bars = "#" * (total // 100)
    print(product, bars, "$", total)
    
    
    
    
    
    
    
    # =================================
# BUSINESS SALES ANALYSIS REPORT
# =================================

print("\n")
print("BUSINESS SALES ANALYSIS REPORT")
print("==============================")

print("\n1. What product generated the most sales?")
print("Answer:", best_product)

print("\n2. Which region generated the most sales?")
print("Answer:", best_region)

print("\n3. What was the average transaction?")
print("Answer: $", round(average_sales, 2))

print("\n4. Business Recommendation:")
print("The business should focus on its")
print("best-selling products and strongest")
print("sales regions to increase revenue.")

