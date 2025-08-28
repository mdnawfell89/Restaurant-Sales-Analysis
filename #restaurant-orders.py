#restaurant-orders
import kagglehub
import pandas as pd
import os
import matplotlib.pyplot as plt
# Download latest version
path = kagglehub.dataset_download("haseebindata/restaurant-orders")


for fname in os.listdir(path):
    if fname.endswith(".csv"):
        df = pd.read_csv(os.path.join(path, fname))

'''data: Index(['Order ID', 'Customer Name', 'Food Item', 'Category', 'Quantity',
       'Price', 'Payment Method', 'Order Time'],
      dtype='object')'''

df['month'] = pd.to_datetime(df['Order Time']).dt.month_name()
df['day'] = pd.to_datetime(df['Order Time']).dt.day_name()
df['hour'] = pd.to_datetime(df['Order Time']).dt.hour


# Set day order explicitly
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
food_prices = df[['Food Item', 'Price']]

# Count occurrences and ensure correct order
day_counts = df['day'].value_counts().reindex(day_order)

#this combines all the food items and their quantities in the column [Quantitiy]
food_totals = df.groupby('Food Item')['Quantity'].sum().reset_index()
#group category and food item by price
food_prices = df.groupby(['Category', 'Food Item'])['Price'].sum().reset_index()
#group payment method by prices to see which method paid the most money
payment_method = df.groupby('Payment Method')['Price'].sum().reset_index()

#this makes the list chronologically sorted
food_totals = food_totals.sort_values(by='Quantity', ascending=False)
food_prices = food_prices.sort_values(by='Price', ascending=False)
payment_method = payment_method.sort_values(by='Price', ascending=False)

#_Plotting_________________________________________________________________________________

# Heatmap of day vs hour
pivot = df.pivot_table(index='day', columns='hour', values='Quantity', aggfunc='sum').reindex(day_order)
import seaborn as sns
plt.figure(figsize=(12, 6))
sns.heatmap(pivot, cmap="YlGnBu")
plt.title("Heatmap of Orders by Day and Hour")
plt.show()

#_______________________________________________________________________________________
plt.figure(figsize=(8, 5))
bars = plt.bar(food_totals['Food Item'], food_totals['Quantity'], color='skyblue', edgecolor='black')
plt.title('Total Orders per Food Item')
plt.xlabel('Food Item')
plt.ylabel('Number of Orders')
plt.xticks(rotation=45)
# Add quantities on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 0.5,  # position
             f'{int(height)}', ha='center', va='bottom', fontsize=8)

plt.tight_layout()
plt.show()
#______________________________________________________________________
orders_per_month = df['month'].value_counts().sort_values(ascending=False)

bars3= plt.bar(orders_per_month.index, orders_per_month.values)
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.title("Orders per Month")
for bar in bars3:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 0.5,  # position
             f'{int(height)}', ha='center', va='bottom', fontsize=8)

plt.show()
#_________________________________________________________________________
orders_per_hour = df['hour'].value_counts()
bars4=plt.bar(orders_per_hour.index, orders_per_hour.values)
plt.xticks(ticks=range(24), labels=[str(h) for h in range(24)])  # 0 to 23

plt.xlabel("Hour")
plt.ylabel("Number of Orders")
plt.title("Orders per Hour")
for bar in bars4:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 0.5,  # position
             f'{int(height)}', ha='center', va='bottom', fontsize=8)
plt.show()
#______________________________________________________________________
orders_per_day = df['day'].value_counts().sort_values(ascending=False)
bars5=plt.bar(orders_per_day.index, orders_per_day.values)
plt.xlabel("day")
plt.ylabel("Number of Orders")
plt.title("Orders per day")

for bar in bars5:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 0.5,  # position
             f'{int(height)}', ha='center', va='bottom', fontsize=8)
plt.show()
#___________________________________________________________________________
from matplotlib.ticker import FuncFormatter

# Define a color map for categories
color_map = {
    'Main': 'blue',
    'Starter': 'green',
    'Dessert': 'pink'
}

# Get colors for each item based on category
colors = food_prices['Category'].map(color_map)

# Create the plot
plt.figure(figsize=(12, 6))
bars6 = plt.bar(food_prices['Food Item'], food_prices['Price'], color=colors)

# Add legend manually
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=color, label=cat) for cat, color in color_map.items()]
plt.legend(handles=legend_elements, title='Category')

# Format y-axis with dollar signs
formatter = FuncFormatter(lambda x, pos: f'${x:,.2f}')
plt.gca().yaxis.set_major_formatter(formatter)

plt.title('Total Food Item Prices by Category')
plt.xlabel('Food Item')
plt.ylabel('Total Price')
plt.xticks(rotation=45)
plt.tight_layout()

for bar in bars6:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 0.5,  # position
             f'${int(height)}', ha='center', va='bottom', fontsize=8)
plt.show()

#_Plots_________________________________________________________________________
plt.figure(figsize=(8, 5))
bars7= plt.bar(payment_method['Payment Method'], payment_method['Price'], color='skyblue', edgecolor='black')

# Format y-axis with dollar signs
formatter = FuncFormatter(lambda x, pos: f'${x:,.2f}')
plt.gca().yaxis.set_major_formatter(formatter)

plt.title('Payment Method')
plt.xlabel('Day')
plt.ylabel('Number of Orders')
plt.xticks(rotation=45)
plt.tight_layout()

for bar in bars7:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 0.5,  # position
             f'${int(height)}', ha='center', va='bottom', fontsize=8)
     
plt.show()

#__________________________________________________ NEW
payment_method.sort_values(by='Price', ascending=False)
category_sales = df.groupby('Category')['Price'].sum()
category_volume = df.groupby('Category')['Quantity'].sum()


df['Order Date'] = pd.to_datetime(df['Order Time']).dt.date
daily_revenue = df.groupby('Order Date')['Price'].sum()

plt.figure(figsize=(12,5))
daily_revenue.plot()
plt.title('Revenue Over Time')
plt.ylabel('Total Revenue')
plt.xlabel('Date')
plt.show()



plt.pie(category_sales, labels=category_sales.index, autopct='%1.1f%%')
plt.title('Revenue Share by Category')
plt.show()