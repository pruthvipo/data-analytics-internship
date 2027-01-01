--1. Basic Aggregate Functions
SELECT
    COUNT(*) AS total_sales,
    SUM(amount) AS total_revenue,
    AVG(amount) AS average_sales,
    MAX(amount) AS highest_sale,
    MIN(amount) AS lowest_sale
FROM sales;


-- 2. Total Revenue by Region
SELECT
    region,
    SUM(amount) AS total_revenue
FROM sales
GROUP BY region;


-- 3. Total Revenue by Product
SELECT
    product,
    SUM(amount) AS total_revenue
FROM sales
GROUP BY product;


-- 4. Count Sales by Product
SELECT
    product,
    COUNT(*) AS total_orders
FROM sales
GROUP BY product;


-- 5. Filter Regions Using HAVING
SELECT
    region,
    SUM(amount) AS total_revenue
FROM sales
GROUP BY region
HAVING SUM(amount) > 100000;


-- 6. Filter Products Using HAVING
SELECT
    product,
    SUM(amount) AS total_revenue
FROM sales
GROUP BY product
HAVING SUM(amount) > 100000;


-- 7. Monthly Revenue
SELECT
    strftime('%Y-%m', sale_date) AS month,
    SUM(amount) AS monthly_revenue
FROM sales
GROUP BY month
ORDER BY month;


-- 8. Top 10 Products by Quantity
SELECT
    product,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY product
ORDER BY total_quantity DESC
LIMIT 10;


-- 9. Average Sales by Region
SELECT
    region,
    AVG(amount) AS average_sales
FROM sales
GROUP BY region;


-- 10. Window Function: Revenue by Region
SELECT
    product,
    region,
    amount,
    SUM(amount) OVER(PARTITION BY region) AS region_total
FROM sales;