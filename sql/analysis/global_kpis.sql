SELECT
    COUNT(DISTINCT InvoiceNo) AS total_orders,
    COUNT(DISTINCT CustomerID) AS total_customers,
    ROUND(SUM(revenue)::NUMERIC, 2) AS total_revenue,
    ROUND(AVG(revenue)::NUMERIC, 2) AS avg_order_value
FROM clean_data;