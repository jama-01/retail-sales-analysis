SELECT
    day_of_week,
    COUNT(DISTINCT InvoiceNo) AS num_orders,
    ROUND(SUM(revenue)::NUMERIC, 2) AS total_revenue
FROM clean_data
GROUP BY day_of_week
ORDER BY day_of_week;