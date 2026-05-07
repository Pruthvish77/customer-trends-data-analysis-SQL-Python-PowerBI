import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Load the dataset
df = pd.read_csv('customer_shopping_behavior.csv')

print("Dataset Info:")
print(df.info())
print("\n" + "="*50 + "\n")

# Create output directory for charts
import os
if not os.path.exists('charts'):
    os.makedirs('charts')

# 1. Demographic Analysis
print("1. Creating Demographic Analysis Charts...")

# Age Distribution
plt.figure(figsize=(12, 6))
sns.histplot(data=df, x='Age', bins=20, kde=True, color='skyblue')
plt.title('Age Distribution of Customers', fontsize=16, fontweight='bold')
plt.xlabel('Age', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('charts/age_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# Gender Distribution
plt.figure(figsize=(8, 6))
gender_counts = df['Gender'].value_counts()
colors = ['#FF6B6B', '#4ECDC4']
plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', 
        colors=colors, startangle=90, explode=(0.05, 0))
plt.title('Gender Distribution', fontsize=16, fontweight='bold')
plt.axis('equal')
plt.tight_layout()
plt.savefig('charts/gender_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# 2. Purchase Analysis
print("2. Creating Purchase Analysis Charts...")

# Category Distribution
plt.figure(figsize=(14, 6))
category_counts = df['Category'].value_counts()
bars = plt.bar(category_counts.index, category_counts.values, color='steelblue')
plt.title('Purchase Distribution by Category', fontsize=16, fontweight='bold')
plt.xlabel('Category', fontsize=12)
plt.ylabel('Number of Purchases', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/category_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# Purchase Amount Distribution
plt.figure(figsize=(12, 6))
sns.histplot(data=df, x='Purchase Amount (USD)', bins=30, kde=True, color='lightcoral')
plt.title('Purchase Amount Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Purchase Amount (USD)', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('charts/purchase_amount_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# 3. Revenue Analysis
print("3. Creating Revenue Analysis Charts...")

# Revenue by Category
plt.figure(figsize=(14, 6))
revenue_by_category = df.groupby('Category')['Purchase Amount (USD)'].sum().sort_values(ascending=False)
bars = plt.bar(revenue_by_category.index, revenue_by_category.values, color='forestgreen')
plt.title('Total Revenue by Category', fontsize=16, fontweight='bold')
plt.xlabel('Category', fontsize=12)
plt.ylabel('Revenue (USD)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'${int(height):,}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/revenue_by_category.png', dpi=300, bbox_inches='tight')
plt.close()

# Revenue by Gender
plt.figure(figsize=(10, 6))
revenue_by_gender = df.groupby('Gender')['Purchase Amount (USD)'].sum()
colors = ['#FF6B6B', '#4ECDC4']
bars = plt.bar(revenue_by_gender.index, revenue_by_gender.values, color=colors)
plt.title('Total Revenue by Gender', fontsize=16, fontweight='bold')
plt.xlabel('Gender', fontsize=12)
plt.ylabel('Revenue (USD)', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'${int(height):,}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/revenue_by_gender.png', dpi=300, bbox_inches='tight')
plt.close()

# 4. Seasonal Analysis
print("4. Creating Seasonal Analysis Charts...")

# Purchases by Season
plt.figure(figsize=(12, 6))
season_counts = df['Season'].value_counts()
season_order = ['Spring', 'Summer', 'Fall', 'Winter']
season_counts = season_counts.reindex(season_order)
colors = ['#90EE90', '#FFD700', '#FF6347', '#87CEEB']
bars = plt.bar(season_counts.index, season_counts.values, color=colors)
plt.title('Purchase Distribution by Season', fontsize=16, fontweight='bold')
plt.xlabel('Season', fontsize=12)
plt.ylabel('Number of Purchases', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/seasonal_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# 5. Review Rating Analysis
print("5. Creating Review Rating Analysis Charts...")

# Review Rating Distribution
plt.figure(figsize=(12, 6))
sns.histplot(data=df, x='Review Rating', bins=20, kde=True, color='purple')
plt.title('Review Rating Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Review Rating', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('charts/review_rating_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# Average Rating by Category
plt.figure(figsize=(14, 6))
avg_rating_by_category = df.groupby('Category')['Review Rating'].mean().sort_values(ascending=False)
bars = plt.bar(avg_rating_by_category.index, avg_rating_by_category.values, color='orange')
plt.title('Average Review Rating by Category', fontsize=16, fontweight='bold')
plt.xlabel('Category', fontsize=12)
plt.ylabel('Average Rating', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
plt.ylim(2.5, 4.5)
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:.2f}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/avg_rating_by_category.png', dpi=300, bbox_inches='tight')
plt.close()

# 6. Payment Methods Analysis
print("6. Creating Payment Methods Analysis Charts...")

# Payment Method Distribution
plt.figure(figsize=(14, 6))
payment_counts = df['Payment Method'].value_counts()
bars = plt.bar(payment_counts.index, payment_counts.values, color='teal')
plt.title('Payment Method Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Payment Method', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/payment_methods.png', dpi=300, bbox_inches='tight')
plt.close()

# 7. Shipping Analysis
print("7. Creating Shipping Analysis Charts...")

# Shipping Type Distribution
plt.figure(figsize=(12, 6))
shipping_counts = df['Shipping Type'].value_counts()
colors = plt.cm.Set3(range(len(shipping_counts)))
bars = plt.bar(shipping_counts.index, shipping_counts.values, color=colors)
plt.title('Shipping Type Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Shipping Type', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/shipping_types.png', dpi=300, bbox_inches='tight')
plt.close()

# 8. Subscription Analysis
print("8. Creating Subscription Analysis Charts...")

# Subscription Status
plt.figure(figsize=(8, 6))
subscription_counts = df['Subscription Status'].value_counts()
colors = ['#2ECC71', '#E74C3C']
bars = plt.bar(subscription_counts.index, subscription_counts.values, color=colors)
plt.title('Subscription Status Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Subscription Status', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/subscription_status.png', dpi=300, bbox_inches='tight')
plt.close()

# Average Purchase by Subscription Status
plt.figure(figsize=(10, 6))
avg_purchase_by_subscription = df.groupby('Subscription Status')['Purchase Amount (USD)'].mean()
colors = ['#2ECC71', '#E74C3C']
bars = plt.bar(avg_purchase_by_subscription.index, avg_purchase_by_subscription.values, color=colors)
plt.title('Average Purchase Amount by Subscription Status', fontsize=16, fontweight='bold')
plt.xlabel('Subscription Status', fontsize=12)
plt.ylabel('Average Purchase (USD)', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'${height:.2f}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/avg_purchase_by_subscription.png', dpi=300, bbox_inches='tight')
plt.close()

# 9. Discount Analysis
print("9. Creating Discount Analysis Charts...")

# Discount Applied
plt.figure(figsize=(8, 6))
discount_counts = df['Discount Applied'].value_counts()
colors = ['#3498DB', '#95A5A6']
bars = plt.bar(discount_counts.index, discount_counts.values, color=colors)
plt.title('Discount Applied Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Discount Applied', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/discount_applied.png', dpi=300, bbox_inches='tight')
plt.close()

# 10. Frequency of Purchases
print("10. Creating Frequency Analysis Charts...")

# Purchase Frequency Distribution
plt.figure(figsize=(12, 6))
frequency_counts = df['Frequency of Purchases'].value_counts()
frequency_order = ['Weekly', 'Fortnightly', 'Monthly', 'Quarterly', 'Annually']
frequency_counts = frequency_counts.reindex(frequency_order)
colors = plt.cm.Pastel1(range(len(frequency_counts)))
bars = plt.bar(frequency_counts.index, frequency_counts.values, color=colors)
plt.title('Frequency of Purchases Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Frequency', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/purchase_frequency.png', dpi=300, bbox_inches='tight')
plt.close()

# 11. Location Analysis
print("11. Creating Location Analysis Charts...")

# Top 10 Locations by Purchase Count
plt.figure(figsize=(14, 6))
location_counts = df['Location'].value_counts().head(10)
bars = plt.bar(location_counts.index, location_counts.values, color='mediumslateblue')
plt.title('Top 10 Locations by Purchase Count', fontsize=16, fontweight='bold')
plt.xlabel('Location', fontsize=12)
plt.ylabel('Number of Purchases', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/top_locations.png', dpi=300, bbox_inches='tight')
plt.close()

# 12. Size Analysis
print("12. Creating Size Analysis Charts...")

# Size Distribution
plt.figure(figsize=(10, 6))
size_counts = df['Size'].value_counts()
size_order = ['S', 'M', 'L', 'XL']
size_counts = size_counts.reindex(size_order)
colors = ['#FFB6C1', '#87CEFA', '#98FB98', '#DDA0DD']
bars = plt.bar(size_counts.index, size_counts.values, color=colors)
plt.title('Size Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Size', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/size_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# 13. Previous Purchases Analysis
print("13. Creating Previous Purchases Analysis Charts...")

# Previous Purchases Distribution
plt.figure(figsize=(12, 6))
sns.histplot(data=df, x='Previous Purchases', bins=20, kde=True, color='crimson')
plt.title('Previous Purchases Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Number of Previous Purchases', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('charts/previous_purchases_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# Customer Segmentation based on Previous Purchases
df['Customer Segment'] = pd.cut(df['Previous Purchases'], 
                                bins=[-1, 1, 10, float('inf')], 
                                labels=['New', 'Returning', 'Loyal'])
segment_counts = df['Customer Segment'].value_counts()
plt.figure(figsize=(10, 6))
colors = ['#3498DB', '#E67E22', '#9B59B6']
bars = plt.bar(segment_counts.index, segment_counts.values, color=colors)
plt.title('Customer Segmentation by Previous Purchases', fontsize=16, fontweight='bold')
plt.xlabel('Customer Segment', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/customer_segmentation.png', dpi=300, bbox_inches='tight')
plt.close()

# 14. Color Analysis
print("14. Creating Color Analysis Charts...")

# Top 10 Colors by Purchase Count
plt.figure(figsize=(14, 6))
color_counts = df['Color'].value_counts().head(10)
bars = plt.bar(color_counts.index, color_counts.values, color='darkgoldenrod')
plt.title('Top 10 Colors by Purchase Count', fontsize=16, fontweight='bold')
plt.xlabel('Color', fontsize=12)
plt.ylabel('Number of Purchases', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/top_colors.png', dpi=300, bbox_inches='tight')
plt.close()

# 15. Top Products Analysis
print("15. Creating Top Products Analysis Charts...")

# Top 10 Products by Purchase Count
plt.figure(figsize=(14, 6))
product_counts = df['Item Purchased'].value_counts().head(10)
bars = plt.bar(product_counts.index, product_counts.values, color='olivedrab')
plt.title('Top 10 Products by Purchase Count', fontsize=16, fontweight='bold')
plt.xlabel('Product', fontsize=12)
plt.ylabel('Number of Purchases', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/top_products.png', dpi=300, bbox_inches='tight')
plt.close()

# 16. Correlation Heatmap
print("16. Creating Correlation Heatmap...")

# Create numeric columns for correlation
numeric_df = df[['Age', 'Purchase Amount (USD)', 'Review Rating', 'Previous Purchases']]
plt.figure(figsize=(10, 8))
correlation_matrix = numeric_df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, 
            square=True, linewidths=1, cbar_kws={"shrink": 0.8})
plt.title('Correlation Heatmap of Numeric Variables', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()

# 17. Age vs Purchase Amount Scatter Plot
print("17. Creating Age vs Purchase Amount Analysis...")

plt.figure(figsize=(12, 6))
sns.scatterplot(data=df, x='Age', y='Purchase Amount (USD)', hue='Gender', alpha=0.6)
plt.title('Age vs Purchase Amount by Gender', fontsize=16, fontweight='bold')
plt.xlabel('Age', fontsize=12)
plt.ylabel('Purchase Amount (USD)', fontsize=12)
plt.grid(True, alpha=0.3)
plt.legend(title='Gender')
plt.tight_layout()
plt.savefig('charts/age_vs_purchase_amount.png', dpi=300, bbox_inches='tight')
plt.close()

print("\n" + "="*50)
print("All charts have been generated successfully!")
print(f"Total charts created: {len([f for f in os.listdir('charts') if f.endswith('.png')])}")
print("Charts are saved in the 'charts' directory.")
print("="*50)
