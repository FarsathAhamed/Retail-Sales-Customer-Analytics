
-- Top 10 merchandise products by revenue
-- Exclude known postage and manual-charge codes

SELECT
    StockCode,
    MAX(Description) AS Product,
    COUNT(DISTINCT InvoiceNo) AS TotalOrders,
    SUM(Quantity) AS UnitsSold,
    ROUND(SUM(Revenue), 2) AS TotalRevenue
FROM sales
WHERE UPPER(TRIM(StockCode)) NOT IN
    ('DOT', 'POST', 'M')
GROUP BY StockCode
ORDER BY SUM(Revenue) DESC
LIMIT 10;
