
SELECT
    strftime('%Y-%m', InvoiceDate) AS SalesMonth,
    COUNT(DISTINCT InvoiceNo) AS TotalOrders,
    SUM(Quantity) AS UnitsSold,
    ROUND(SUM(Revenue), 2) AS TotalRevenue
FROM sales
GROUP BY strftime('%Y-%m', InvoiceDate)
ORDER BY SalesMonth;
