SELECT
    COUNT(*) FILTER (WHERE CustomerID IS NULL) AS missing_customers,
    COUNT(*) FILTER (WHERE Description IS NULL OR TRIM(Description) = '') AS missing_description
FROM online_retail;