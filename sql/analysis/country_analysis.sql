SELECT
    Country,
    COUNT(DISTINCT InvoiceNo) AS num_orders,
    COUNT(DISTINCT CustomerID) AS num_customers,
    ROUND(SUM(revenue)::NUMERIC, 2) AS total_revenue,
    ROUND(AVG(revenue)::NUMERIC, 2) AS avg_order_value
FROM clean_data
GROUP BY Country
ORDER BY total_revenue DESC;