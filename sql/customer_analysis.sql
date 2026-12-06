
-- Customer Purchasing Behaviour Analysis

SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS TotalOrders,
    ROUND(SUM(Revenue), 2) AS TotalSpent,
    ROUND(
        SUM(Revenue) * 1.0 /
        COUNT(DISTINCT InvoiceNo),
        2
    ) AS AverageOrderValue,
    SUM(Quantity) AS TotalUnitsPurchased,
    MIN(InvoiceDate) AS FirstPurchase,
    MAX(InvoiceDate) AS LastPurchase
FROM sales
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY SUM(Revenue) DESC;
