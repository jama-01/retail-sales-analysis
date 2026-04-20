SELECT
    month,
    SUM(revenue) AS monthly_revenue,
    SUM(SUM(revenue)) OVER (ORDER BY month) AS cumulative_revenue
FROM clean_data
GROUP BY month
ORDER BY month;