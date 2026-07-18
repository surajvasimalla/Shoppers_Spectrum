CREATE DATABASE shopper_spectrum;
USE shopper_spectrum;
SELECT COUNT(*) FROM online_retail;
SELECT *
FROM online_retail
LIMIT 10;

SELECT COUNT(*) AS Total_Records
FROM online_retail;

SELECT COUNT(DISTINCT CustomerID) AS Total_Customers
FROM online_retail;

SELECT COUNT(DISTINCT Description) AS Total_Products
FROM online_retail;

SELECT
ROUND(SUM(TotalPrice),2) AS Total_Revenue
FROM online_retail;

SELECT
ROUND(AVG(TotalPrice),2) AS Average_Order_Value
FROM online_retail;

SELECT
Country,
ROUND(SUM(TotalPrice),2) AS Revenue
FROM online_retail
GROUP BY Country
ORDER BY Revenue DESC;

SELECT

Description,

SUM(Quantity) AS Quantity_Sold

FROM online_retail

GROUP BY Description

ORDER BY Quantity_Sold DESC

LIMIT 10;

SELECT

CustomerID,

ROUND(SUM(TotalPrice),2) AS Spending

FROM online_retail

GROUP BY CustomerID

ORDER BY Spending DESC

LIMIT 10;

SELECT

Country,

COUNT(DISTINCT CustomerID) AS Customers

FROM online_retail

GROUP BY Country

ORDER BY Customers DESC;

SELECT

Country,

ROUND(SUM(TotalPrice),2) AS Revenue

FROM online_retail

GROUP BY Country

ORDER BY Revenue DESC;

SELECT

DATE_FORMAT(InvoiceDate,'%Y-%m') AS Month,

ROUND(SUM(TotalPrice),2) AS Revenue

FROM online_retail

GROUP BY Month

ORDER BY Month;

SELECT

DATE(InvoiceDate) AS Date,

ROUND(SUM(TotalPrice),2) AS Revenue

FROM online_retail

GROUP BY Date

ORDER BY Date;

SELECT

Description,

SUM(Quantity) AS Quantity

FROM online_retail

GROUP BY Description

ORDER BY Quantity DESC

LIMIT 20;

SELECT

Description,

ROUND(SUM(TotalPrice),2) AS Revenue

FROM online_retail

GROUP BY Description

ORDER BY Revenue DESC

LIMIT 20;

SELECT

CustomerID,

SUM(Quantity) AS Products_Bought

FROM online_retail

GROUP BY CustomerID

ORDER BY Products_Bought DESC

LIMIT 20;

SELECT

ROUND(AVG(UnitPrice),2) AS Average_Price

FROM online_retail;

SELECT

Description,

MAX(UnitPrice) AS Price

FROM online_retail

GROUP BY Description

ORDER BY Price DESC

LIMIT 20;

SELECT

CustomerID,

COUNT(DISTINCT InvoiceNo) AS Orders

FROM online_retail

GROUP BY CustomerID

ORDER BY Orders DESC

LIMIT 20;

SELECT

CustomerID,

ROUND(SUM(TotalPrice),2) AS Revenue

FROM online_retail

GROUP BY CustomerID

ORDER BY Revenue DESC

LIMIT 20;

SELECT

Country,

SUM(Quantity) AS Quantity

FROM online_retail

GROUP BY Country

ORDER BY Quantity DESC;

SELECT

Country,

COUNT(DISTINCT InvoiceNo) AS Orders

FROM online_retail

GROUP BY Country

ORDER BY Orders DESC;

SELECT

MONTHNAME(InvoiceDate) AS Month,

ROUND(SUM(TotalPrice),2) AS Revenue

FROM online_retail

GROUP BY Month

ORDER BY Revenue DESC;.

SELECT

CustomerID,

COUNT(*) AS Purchase_Frequency

FROM online_retail

GROUP BY CustomerID

ORDER BY Purchase_Frequency DESC

LIMIT 20;

