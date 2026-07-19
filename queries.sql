-- 1. Top 5 Best-Selling Artists
SELECT 
    ar.Name AS ArtistName, 
    SUM(il.UnitPrice * il.Quantity) AS TotalSales
FROM Artist ar
JOIN Album al ON ar.ArtistId = al.ArtistId
JOIN Track t ON al.AlbumId = t.AlbumId
JOIN InvoiceLine il ON t.TrackId = il.TrackId
GROUP BY 1
ORDER BY 2 DESC
LIMIT 5;

-- 2. Most Profitable Music Genre
SELECT 
    g.Name AS GenreName, 
    SUM(il.UnitPrice * il.Quantity) AS TotalSales
FROM Genre g
JOIN Track t ON g.GenreId = t.GenreId
JOIN InvoiceLine il ON t.TrackId = il.TrackId
GROUP BY 1
ORDER BY 2 DESC;

-- 3. Top Purchasing Countries
SELECT 
    BillingCountry, 
    SUM(Total) AS TotalRevenue
FROM Invoice
GROUP BY 1
ORDER BY 2 DESC
LIMIT 10;

-- 4. Monthly Sales Trends (Seasonality)
SELECT 
    strftime('%m', InvoiceDate) AS Month, 
    SUM(Total) AS MonthlySales
FROM Invoice
GROUP BY 1
ORDER BY 1;

-- 5. Top Performing Sales Support Employees
SELECT 
    e.FirstName || ' ' || e.LastName AS EmployeeName, 
    SUM(i.Total) AS TotalSalesHandled
FROM Employee e
JOIN Customer c ON e.EmployeeId = c.SupportRepId
JOIN Invoice i ON c.CustomerId = i.CustomerId
GROUP BY 1
ORDER BY 2 DESC;
