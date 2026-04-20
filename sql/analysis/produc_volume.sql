SELECT
    description_clean AS product,
    SUM(quantity) AS total_units_sold,
    ROUND(SUM(revenue)::NUMERIC, 2) AS total_revenue
FROM clean_data
GROUP BY description_clean
ORDER BY total_units_sold DESC
LIMIT 10;