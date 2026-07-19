import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_theme(style="whitegrid")

# 1. Top 5 Artists Bar Chart
df_artists = pd.read_csv('top_artists.csv')
plt.figure(figsize=(10, 6))
sns.barplot(data=df_artists, x='TotalSales', y='ArtistName', palette='viridis')
plt.title('Top 5 Best-Selling Artists')
plt.xlabel('Total Sales ($)')
plt.ylabel('Artist Name')
plt.tight_layout()
plt.savefig('top_artists_chart.png')
plt.close()

# 2. Monthly Sales Line Chart
df_monthly = pd.read_csv('monthly_sales.csv')
# Map month numbers to names
month_map = {'01': 'Jan', '02': 'Feb', '03': 'Mar', '04': 'Apr', '05': 'May', '06': 'Jun', 
             '07': 'Jul', '08': 'Aug', '09': 'Sep', '10': 'Oct', '11': 'Nov', '12': 'Dec'}
df_monthly['MonthName'] = df_monthly['Month'].astype(str).str.zfill(2).map(month_map)

plt.figure(figsize=(10, 6))
sns.lineplot(data=df_monthly, x='MonthName', y='MonthlySales', marker='o', color='b')
plt.title('Monthly Sales Trend (Seasonality)')
plt.xlabel('Month')
plt.ylabel('Total Sales ($)')
plt.tight_layout()
plt.savefig('monthly_sales_chart.png')
plt.close()

# 3. Top Genres Pie Chart
df_genres = pd.read_csv('top_genres.csv').head(5) # Top 5 genres
plt.figure(figsize=(8, 8))
plt.pie(df_genres['TotalSales'], labels=df_genres['GenreName'], autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
plt.title('Top 5 Music Genres by Sales')
plt.tight_layout()
plt.savefig('top_genres_chart.png')
plt.close()

print("Visualizations saved as PNG files.")
