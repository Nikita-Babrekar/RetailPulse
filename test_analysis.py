from utils.analysis import *

print("\n1. SALES KPIs")
print(get_sales_kpis())

print("\n2. MONTHLY SALES")
print(get_monthly_sales().head())

print("\n3. CATEGORY PERFORMANCE")
print(get_category_performance())

print("\n4. REGION PERFORMANCE")
print(get_region_performance())

print("\n5. TOP 10 PRODUCTS")
print(get_top_products())

print("\n6. CUSTOMER METRICS")
print(get_customer_metrics())

print("\n7. TOP CUSTOMERS")
print(get_top_customers())

print("\n8. LOSS-MAKING PRODUCTS")
print(get_loss_making_products().head())