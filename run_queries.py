import sqlite3
import pandas as pd

def run_query(query, db_path='Chinook.sqlite'):
    with sqlite3.connect(db_path) as conn:
        return pd.read_sql_query(query, conn)

# Define queries
queries = {
    'top_artists': """
        SELECT ar.Name AS ArtistName, SUM(il.UnitPrice * il.Quantity) AS TotalSales
        FROM Artist ar
        JOIN Album al ON ar.ArtistId = al.ArtistId
        JOIN Track t ON al.AlbumId = t.AlbumId
        JOIN InvoiceLine il ON t.TrackId = il.TrackId
        GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
    """,
    'top_genres': """
        SELECT g.Name AS GenreName, SUM(il.UnitPrice * il.Quantity) AS TotalSales
        FROM Genre g
        JOIN Track t ON g.GenreId = t.GenreId
        JOIN InvoiceLine il ON t.TrackId = il.TrackId
        GROUP BY 1 ORDER BY 2 DESC;
    """,
    'top_countries': """
        SELECT BillingCountry, SUM(Total) AS TotalRevenue
        FROM Invoice GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
    """,
    'monthly_sales': """
        SELECT strftime('%m', InvoiceDate) AS Month, SUM(Total) AS MonthlySales
        FROM Invoice GROUP BY 1 ORDER BY 1;
    """,
    'top_employees': """
        SELECT e.FirstName || ' ' || e.LastName AS EmployeeName, SUM(i.Total) AS TotalSalesHandled
        FROM Employee e
        JOIN Customer c ON e.EmployeeId = c.SupportRepId
        JOIN Invoice i ON c.CustomerId = i.CustomerId
        GROUP BY 1 ORDER BY 2 DESC;
    """
}

# Execute and save
for name, query in queries.items():
    df = run_query(query)
    df.to_csv(f'{name}.csv', index=False)
    print(f"Saved {name}.csv")
