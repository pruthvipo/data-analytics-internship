-- DAY 2: SQL JOINS
-- Cynaris Solutions Data Analytics Internship

-- 1. INNER JOIN: Sales and Products
SELECT s.id, s.product, p.category, p.unit_price,
       s.region, s.amount, s.sale_date
FROM sales AS s
INNER JOIN products AS p
ON s.product = p.product_name;


-- 2. LEFT JOIN: Sales and Regions
SELECT s.id, s.product, s.region, r.zone,
       s.amount, s.sale_date
FROM sales AS s
LEFT JOIN regions AS r
ON s.region = r.region_name;


-- 3. INNER JOIN: Sales and Dates
SELECT s.id, s.product, s.amount, s.sale_date,
       d.month, d.year
FROM sales AS s
INNER JOIN dates AS d
ON s.sale_date = d.sale_date;


-- 4. COMBINED JOIN: All Four Tables
SELECT s.id, s.product, p.category,
       s.region, r.zone, s.amount,
       s.sale_date, d.month, d.year
FROM sales AS s
INNER JOIN products AS p
ON s.product = p.product_name
LEFT JOIN regions AS r
ON s.region = r.region_name
INNER JOIN dates AS d
ON s.sale_date = d.sale_date;


-- 5. VALIDATE JOIN CARDINALITY
SELECT COUNT(*) AS total_rows,
       COUNT(DISTINCT s.id) AS unique_sales
FROM sales AS s
INNER JOIN products AS p
ON s.product = p.product_name
LEFT JOIN regions AS r
ON s.region = r.region_name
INNER JOIN dates AS d
ON s.sale_date = d.sale_date;


-- 6. CREATE FINAL JOINED TABLE
CREATE TABLE joined_sales AS
SELECT s.id, s.product, p.category,
       s.region, r.zone, s.amount,
       s.sale_date, d.month, d.year
FROM sales AS s
INNER JOIN products AS p
ON s.product = p.product_name
LEFT JOIN regions AS r
ON s.region = r.region_name
INNER JOIN dates AS d
ON s.sale_date = d.sale_date;