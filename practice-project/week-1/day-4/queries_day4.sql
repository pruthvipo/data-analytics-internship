-- 1. Non-Correlated Subquery: Above-Average Sales

SELECT *
FROM sales
WHERE amount > (
    SELECT AVG(amount)
    FROM sales
);


-- 2. Correlated Subquery: Highest Sale in Each Region

SELECT
    s1.region,
    s1.product,
    s1.amount
FROM sales s1
WHERE s1.amount = (
    SELECT MAX(s2.amount)
    FROM sales s2
    WHERE s2.region = s1.region
);


-- 3. Rewrite Subquery Using CTE

WITH average_sales AS (
    SELECT AVG(amount) AS avg_amount
    FROM sales
)
SELECT *
FROM sales
WHERE amount > (
    SELECT avg_amount
    FROM average_sales
);


-- 4. Chain Two CTEs

WITH regional_sales AS (
    SELECT
        region,
        SUM(amount) AS total_revenue
    FROM sales
    GROUP BY region
),
high_revenue AS (
    SELECT *
    FROM regional_sales
    WHERE total_revenue > 100000
)
SELECT *
FROM high_revenue;


-- 5. CTE: Monthly Running Total

WITH monthly_sales AS (
    SELECT
        strftime('%Y-%m', sale_date) AS month,
        SUM(amount) AS monthly_revenue
    FROM sales
    GROUP BY month
)
SELECT
    month,
    monthly_revenue,
    SUM(monthly_revenue) OVER (
        ORDER BY month
    ) AS running_total
FROM monthly_sales;


-- 6. CTE: Year-over-Year Revenue Comparison

WITH yearly_sales AS (
    SELECT
        strftime('%Y', sale_date) AS year,
        strftime('%m', sale_date) AS month,
        SUM(amount) AS revenue
    FROM sales
    GROUP BY year, month
)
SELECT
    year,
    month,
    revenue,
    LAG(revenue) OVER (
        PARTITION BY month
        ORDER BY year
    ) AS previous_year_revenue
FROM yearly_sales;


-- 7. RANK: Revenue by Region

WITH regional_sales AS (
    SELECT
        region,
        SUM(amount) AS total_revenue
    FROM sales
    GROUP BY region
)
SELECT
    region,
    total_revenue,
    RANK() OVER (
        ORDER BY total_revenue DESC
    ) AS revenue_rank
FROM regional_sales;


-- 8. Top Product in Each Region

WITH product_sales AS (
    SELECT
        region,
        product,
        SUM(amount) AS total_revenue
    FROM sales
    GROUP BY region, product
)
SELECT
    p1.region,
    p1.product,
    p1.total_revenue
FROM product_sales p1
WHERE p1.total_revenue = (
    SELECT MAX(p2.total_revenue)
    FROM product_sales p2
    WHERE p2.region = p1.region
);