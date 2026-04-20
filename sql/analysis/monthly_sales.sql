SELECT
    month,
    COUNT(DISTINCT InvoiceNo) AS num_orders,
    ROUND(SUM(revenue)::NUMERIC, 2) AS total_revenue
FROM clean_data
GROUP BY month
ORDER BY month;