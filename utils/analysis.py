from utils.database import execute_query


def get_sales_kpis():
    query = """
    SELECT
        ROUND(SUM(Sales), 2) AS Total_Revenue,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        COUNT(DISTINCT "Order ID") AS Total_Orders,
        COUNT(DISTINCT "Customer ID") AS Total_Customers,
        ROUND(
            SUM(Profit) * 100.0 / NULLIF(SUM(Sales), 0),
            2
        ) AS Profit_Margin
    FROM sales;
    """
    return execute_query(query)


def get_monthly_sales():
    query = """
    SELECT
        strftime('%Y-%m', "Order Date") AS Month,
        ROUND(SUM(Sales), 2) AS Revenue,
        ROUND(SUM(Profit), 2) AS Profit
    FROM sales
    GROUP BY Month
    ORDER BY Month;
    """
    return execute_query(query)


def get_category_performance():
    query = """
    SELECT
        Category,
        ROUND(SUM(Sales), 2) AS Revenue,
        ROUND(SUM(Profit), 2) AS Profit,
        SUM(Quantity) AS Units_Sold
    FROM sales
    GROUP BY Category
    ORDER BY Revenue DESC;
    """
    return execute_query(query)


def get_region_performance():
    query = """
    SELECT
        Region,
        ROUND(SUM(Sales), 2) AS Revenue,
        ROUND(SUM(Profit), 2) AS Profit,
        COUNT(DISTINCT "Order ID") AS Orders
    FROM sales
    GROUP BY Region
    ORDER BY Revenue DESC;
    """
    return execute_query(query)


def get_top_products(limit=10):
    query = f"""
    SELECT
        "Product Name" AS Product,
        ROUND(SUM(Sales), 2) AS Revenue,
        ROUND(SUM(Profit), 2) AS Profit,
        SUM(Quantity) AS Units_Sold
    FROM sales
    GROUP BY "Product Name"
    ORDER BY Revenue DESC
    LIMIT {int(limit)};
    """
    return execute_query(query)


def get_customer_metrics():
    query = """
    SELECT
        COUNT(DISTINCT "Customer ID") AS Total_Customers,
        ROUND(
            SUM(Sales) / NULLIF(COUNT(DISTINCT "Order ID"), 0),
            2
        ) AS Average_Order_Value,
        ROUND(
            SUM(Sales) / NULLIF(COUNT(DISTINCT "Customer ID"), 0),
            2
        ) AS Revenue_Per_Customer
    FROM sales;
    """
    return execute_query(query)


def get_top_customers(limit=10):
    query = f"""
    SELECT
        "Customer Name" AS Customer,
        COUNT(DISTINCT "Order ID") AS Orders,
        ROUND(SUM(Sales), 2) AS Revenue,
        ROUND(SUM(Profit), 2) AS Profit
    FROM sales
    GROUP BY "Customer ID", "Customer Name"
    ORDER BY Revenue DESC
    LIMIT {int(limit)};
    """
    return execute_query(query)


def get_loss_making_products():
    query = """
    SELECT
        "Product Name" AS Product,
        ROUND(SUM(Sales), 2) AS Revenue,
        ROUND(SUM(Profit), 2) AS Profit
    FROM sales
    GROUP BY "Product Name"
    HAVING SUM(Profit) < 0
    ORDER BY Profit ASC;
    """
    return execute_query(query)