
-- Country-wise Sales Performance

SELECT
    Country,
    COUNT(DISTINCT InvoiceNo) AS TotalOrders,
    COUNT(DISTINCT CustomerID) AS UniqueCustomers,
    SUM(Quantity) AS UnitsSold,
    ROUND(SUM(Revenue), 2) AS TotalRevenue
FROM sales
GROUP BY Country
ORDER BY SUM(Revenue) DESC;
