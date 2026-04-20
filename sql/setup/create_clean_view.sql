CREATE OR REPLACE VIEW clean_data AS
SELECT
    InvoiceNo,
    StockCode,
    UPPER(TRIM(Description)) AS description_clean, -- standardisation pour éviter doublons
    Quantity,
    CAST(REPLACE(UnitPrice, ',', '.') AS NUMERIC) AS unit_price,
    Quantity * CAST(REPLACE(UnitPrice, ',', '.') AS NUMERIC) AS revenue,
    CustomerID,
    Country,
    InvoiceDate,
    DATE_TRUNC('month', InvoiceDate) AS month,
    EXTRACT(DOW FROM InvoiceDate) AS day_of_week
FROM online_retail
WHERE Quantity > 0;
