import numpy as np
import pandas as pd
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv(r'C:\Users\HP\Downloads\googleplaystore.csv')

df.head()
print(df.isnull().sum())

# Fill missing 'Rating' with median (since numeric)
if 'Rating' in df.columns:
    df['Rating'] = df['Rating'].fillna(df['Rating'].median())

# Fill missing 'Type' and 'Content Rating' with mode (most frequent value)
for col in ['Type', 'Content Rating']:
    if col in df.columns:
        df[col] = df[col].fillna(df[col].mode()[0])

# Fill missing 'Android Ver' and 'Current Ver' with "Varies with device"
for col in ['Android Ver', 'Current Ver']:
    if col in df.columns:
        df[col] = df[col].fillna('Varies with device')

# Converting Data Types
# Convert 'Reviews' and 'Installs' to numeric (remove symbols like +, ,)
if 'Reviews' in df.columns:
    df['Reviews'] = pd.to_numeric(df['Reviews'], errors='coerce')

if 'Installs' in df.columns:
    df['Installs'] = df['Installs'].astype(str).str.replace('[+,]', '', regex=True)
    df['Installs'] = pd.to_numeric(df['Installs'], errors='coerce')

# Convert 'Price' to numeric (remove $ sign)
if 'Price' in df.columns:
    df['Price'] = df['Price'].astype(str).str.replace(r'[^0-9.]', '', regex=True)
    df['Price'] = pd.to_numeric(df['Price'], errors='coerce')

# Convert 'Size' column to bytes
def convert_to_bytes(size):
    try:
        size = str(size).strip()
        if 'M' in size:
            return float(size.replace('M', '')) * 1024 * 1024
        elif 'k' in size or 'K' in size:
            return float(size.replace('k', '').replace('K', '')) * 1024
        elif 'Varies with device' in size or size == '' or size.lower() == 'nan':
            return np.nan
        else:
            return np.nan
    except:
        return np.nan

if 'Size' in df.columns:
    df['Size_in_bytes'] = df['Size'].apply(convert_to_bytes)

#Removing Duplicates
before = df.shape[0]
df.drop_duplicates(inplace=True)
after = df.shape[0]
print(f"\nRemoved {before - after} duplicate rows successfully!")

#Final Clean Summary
print("\nAfter cleaning:")
print("Rows:", df.shape[0], " | Columns:", df.shape[1])
print(df.isnull().sum())

print("\nData Types After Cleaning:")
print(df.dtypes)

print("\nPreview of cleaned dataset:")
print(df.head())

#Rating Distribution
plt.figure(figsize=(8,5))
sns.histplot(df['Rating'], bins=30, kde=True, color='skyblue')
plt.title("Distribution of App Ratings")
plt.xlabel("Rating")
plt.ylabel("Frequency")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# Top 10 Categories by Number of Apps
plt.figure(figsize=(10,6))
top_categories = df['Category'].value_counts().head(10)
sns.barplot(
    x=top_categories.values,
    y=top_categories.index,
    hue=top_categories.index,
    palette='viridis',
    legend=False
)
plt.title("Top 10 App Categories by Count")
plt.xlabel("Number of Apps")
plt.ylabel("Category")
plt.show()

# Relationship between Installs and Rating
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x='Installs', y='Rating', alpha=0.6)
plt.title("Relationship Between Installs and Rating")
plt.xlabel("Number of Installs")
plt.ylabel("App Rating")
plt.xscale('log')  # Installs are heavily skewed
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()

#Free vs Paid Apps Count
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='Type', hue='Type', palette='viridis', legend=False)
plt.title("Distribution of Free vs Paid Apps")
plt.xlabel("App Type")
plt.ylabel("Count")
plt.show()

#Distribution of App Prices (Paid Only)
plt.figure(figsize=(8,5))
paid_apps = df[df['Type'] == 'Paid']
sns.histplot(paid_apps['Price'], bins=30, kde=True, color='coral')
plt.title("Price Distribution of Paid Apps")
plt.xlabel("Price ($)")
plt.ylabel("Number of Apps")
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.show()

#App Size vs Rating
if 'Size_in_bytes' in df.columns:
    df['Size_MB'] = df['Size_in_bytes'] / (1024 * 1024)
    plt.figure(figsize=(8,5))
    sns.scatterplot(data=df, x='Size_MB', y='Rating', alpha=0.6, color='green')
    plt.title("App Size vs Rating")
    plt.xlabel("App Size (MB)")
    plt.ylabel("Rating")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show()
    
# Correlation Heatmap for Numerical Columns-
numeric_cols = ['Rating', 'Reviews', 'Installs', 'Price']
if 'Size_in_bytes' in df.columns:
    numeric_cols.append('Size_in_bytes')

plt.figure(figsize=(8,6))
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Matrix for Key Numeric Features")
plt.show()

df = pd.read_csv(r'C:\Users\HP\Downloads\googleplaystore.csv')

# Convert 'Size' to bytes and MB
def convert_to_bytes(size):
    try:
        size = str(size).strip()
        if 'M' in size:
            return float(size.replace('M', '')) * 1024 * 1024
        elif 'k' in size or 'K' in size:
            return float(size.replace('k', '').replace('K', '')) * 1024
        elif 'Varies with device' in size or size == '' or size.lower() == 'nan':
            return np.nan
        else:
            return np.nan
    except:
        return np.nan

df['Size_in_bytes'] = df['Size'].apply(convert_to_bytes)
df['Size_in_MB'] = df['Size_in_bytes'] / (1024 * 1024)

#Check missing values for ALL columns (including new ones)
missing_count = df.isnull().sum()
missing_percent = (missing_count / len(df)) * 100

missing_summary = pd.DataFrame({
    'Missing Values': missing_count,
    'Missing (%)': missing_percent.round(2)
}).sort_values(by='Missing Values', ascending=False)

#Print missing value summary for all columns
print("🧾 Missing Values Summary (All Columns):\n")
print(missing_summary)

#  Bar chart showing missing values per column
plt.figure(figsize=(10,6))
sns.barplot(x=missing_summary['Missing Values'],y=missing_summary.index,hue=missing_summary.index, palette='viridis',legend=False)
plt.title("Missing Values per Column — Google Play Store Dataset", fontsize=14)
plt.xlabel("Number of Missing Values")
plt.ylabel("Columns")
plt.grid(axis='x', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

plt.figure(figsize=(14,6))
sns.heatmap(df.isnull(),cmap='coolwarm',cbar=False,yticklabels=False)
plt.title("Heatmap of Missing Values (All Columns) — Google Play Store Dataset", fontsize=14)
plt.xlabel("Columns")
plt.ylabel("Data Records")
plt.show()

if 'Installs_category' not in df.columns:
    df['Installs'] = df['Installs'].astype(str).str.replace('[+,]', '', regex=True)
    df['Installs'] = pd.to_numeric(df['Installs'], errors='coerce')

    bins = [0, 1e3, 1e5, 1e6, 1e7, 1e8, 1e9]
    labels = ['<1K', '1K–100K', '100K–1M', '1M–10M', '10M–100M', '100M+']
    df['Installs_category'] = pd.cut(df['Installs'], bins=bins, labels=labels, include_lowest=True)

custom_label_map = {
    '<1K': 'very low',
    '1K–100K': 'low',
    '100K–1M': 'medium',
    '1M–10M': 'high',
    '10M–100M': 'very high',
    '100M+': 'extreme'
}

df['Custom_Label'] = df['Installs_category'].map(custom_label_map)

rating_summary = df.groupby('Custom_Label')['Rating'].describe()
print("Rating Summary by Custom Labels:\n")
print(rating_summary)


nan_rating_counts = df['Custom_Label'].loc[df['Rating'].isnull()].value_counts()
print("\nCustom Labels Containing NaN Ratings:\n")
print(nan_rating_counts)
avg_rating = df.groupby('Custom_Label', observed=False)['Rating'].mean().reset_index()

plt.figure(figsize=(8,5))
sns.barplot(data=avg_rating,x='Custom_Label',y='Rating',hue='Custom_Label',palette='viridis',legend=False)
plt.title("Average Rating by Custom Install Labels", fontsize=14)
plt.xlabel("Custom Install Label")
plt.ylabel("Average Rating")
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')
df = df[(df['Rating'] >= 1) & (df['Rating'] <= 5)]

df['Category'] = df['Category'].astype(str)
df = df[df['Category'].notnull()]

top_rating = (
    df.groupby('Category', observed=True)['Rating']
      .mean()
      .sort_values(ascending=False)
)

print("Average Rating by Category:\n")
print(top_rating)

top_categories = top_rating.head(5).index
valid_cats = [
    cat for cat in top_categories 
    if df[df['Category'] == cat]['Rating'].nunique() >= 2
]
plt.figure(figsize=(10,6))

for cat in valid_cats: sns.kdeplot(
        data=df[df['Category'] == cat]['Rating'],
        fill=True,
        label=cat,
        linewidth=2,
        warn_singular=False    
    )

plt.title("KDE Plot of Ratings for Top 5 Highest-Rated Categories", fontsize=14)
plt.xlabel("Rating")
plt.ylabel("Density")
plt.legend(title="Category")
plt.grid(alpha=0.3)
plt.show()

# Highest-rated category
highest_category = top_rating.idxmax()
highest_value = top_rating.max()

print("\n🏆 Category with Highest Rating:")
print(f"{highest_category} → {highest_value:.2f}")

print("Number of duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Number of duplicate rows after cleaning:", df.duplicated().sum())

