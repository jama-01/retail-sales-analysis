SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS num_orders,
    ROUND(SUM(revenue)::NUMERIC, 2) AS total_revenue
FROM clean_data
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY total_revenue DESC;
