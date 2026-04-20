SELECT
    description_clean AS product,
    COUNT(DISTINCT InvoiceNo) AS num_orders,
    ROUND(SUM(revenue)::NUMERIC, 2) AS total_revenue
FROM clean_data
GROUP BY description_clean
ORDER BY total_revenue DESC
LIMIT 10;