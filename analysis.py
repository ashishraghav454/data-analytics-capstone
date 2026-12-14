# Week 6 Capstone: Online Retail - Cleaning, EDA and Visualization
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

folder = Path(__file__).parent
charts = folder / "charts"
charts.mkdir(exist_ok=True)
report = []


def log(title, value=""):
    text = f"\n=== {title} ===\n{value}"
    print(text)
    report.append(text)


def save_chart(name, title, xlabel, ylabel):
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(charts / name, dpi=150)
    plt.close()


# 1. Load and inspect
print("Loading data, 1-3 minute lag sakte hain...")
df = pd.read_excel(folder / "Online Retail.xlsx", dtype={"InvoiceNo": str, "StockCode": str})
log("Rows and columns", df.shape)
log("Data types", df.dtypes)
log("Missing values", df.isnull().sum())
log("Duplicate rows", df.duplicated().sum())

# 2. Cleaning
df = df.drop_duplicates()
df = df[~df["InvoiceNo"].str.startswith("C")]           # cancelled orders
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]   # incorrect records
df = df[df["StockCode"].str.match(r"^\d{5}")].copy()    # postage, fees etc. are not products
df = df[df["Quantity"] < 70000]                         # 2 huge orders that were later cancelled
df["Description"] = df["Description"].fillna("Unknown").astype(str).str.strip()
df["CustomerID"] = df["CustomerID"].astype("Int64").astype("string").fillna("Guest")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["Month"] = df["InvoiceDate"].dt.strftime("%Y-%m")
df["Weekday"] = df["InvoiceDate"].dt.day_name()
df["Hour"] = df["InvoiceDate"].dt.hour
log("Shape after cleaning", df.shape)
log("Missing values after cleaning", df.isnull().sum())

# 3. EDA
numbers = df[["Quantity", "UnitPrice", "Revenue", "Hour"]]
log("Descriptive statistics", numbers.describe().round(2).to_string())
corr = numbers.corr()
log("Correlation", corr.round(2).to_string())

for col in ["Quantity", "UnitPrice", "Revenue"]:
    q1, q3 = df[col].quantile([0.25, 0.75])
    limit = q3 + 1.5 * (q3 - q1)
    log(f"Outliers in {col}", f"{(df[col] > limit).sum()} rows above {limit:.2f}")

monthly = df.groupby("Month")["Revenue"].sum()
products = df.groupby("Description")["Revenue"].sum().nlargest(10)
countries = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False)
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
weekday = df.groupby("Weekday")["Revenue"].sum().reindex(days, fill_value=0)
hourly = df.groupby("Hour")["Revenue"].sum()

log("Total revenue (GBP)", round(df["Revenue"].sum(), 2))
log("Total orders", df["InvoiceNo"].nunique())
log("Known customers", df.loc[df["CustomerID"] != "Guest", "CustomerID"].nunique())
log("Average order value", round(df.groupby("InvoiceNo")["Revenue"].sum().mean(), 2))
log("Monthly revenue", monthly.round(0).to_string())
log("Top 10 products", products.round(0).to_string())
log("Top 10 countries", countries.head(10).round(0).to_string())
log("Revenue by weekday", weekday.round(0).to_string())
log("Revenue by hour", hourly.round(0).to_string())

# 4. Visualizations
plt.figure(figsize=(10, 5))
monthly.plot(marker="o")
save_chart("1_monthly_revenue.png", "Monthly Revenue (Dec 2011 is a partial month)", "Month", "Revenue (GBP)")

plt.figure(figsize=(11, 6))
products.sort_values().plot(kind="barh")
save_chart("2_top_products.png", "Top 10 Products by Revenue", "Revenue (GBP)", "Product")

plt.figure(figsize=(10, 5))
countries.drop("United Kingdom", errors="ignore").head(10).plot(kind="bar")
save_chart("3_top_countries.png", "Top 10 Countries by Revenue (excluding UK)", "Country", "Revenue (GBP)")

plt.figure(figsize=(9, 5))
weekday.plot(kind="bar")
save_chart("4_weekday_revenue.png", "Revenue by Weekday", "Weekday", "Revenue (GBP)")

plt.figure(figsize=(9, 5))
hourly.plot(kind="bar")
save_chart("5_hourly_revenue.png", "Revenue by Hour of Day", "Hour", "Revenue (GBP)")

plt.figure(figsize=(6, 5))
plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar()
plt.xticks(range(len(corr)), corr.columns, rotation=45)
plt.yticks(range(len(corr)), corr.columns)
for i in range(len(corr)):
    for j in range(len(corr)):
        plt.text(j, i, f"{corr.iat[i, j]:.2f}", ha="center", va="center")
save_chart("6_correlation.png", "Correlation Heatmap", "", "")

# 5. Save outputs
(folder / "eda_summary.txt").write_text("\n".join(report), encoding="utf-8")
df.to_csv(folder / "cleaned_retail.csv", index=False)

# cleaned CSV is large, so keep it out of GitHub
ignore = folder / ".gitignore"
old = ignore.read_text() if ignore.exists() else ""
if "cleaned_retail.csv" not in old:
    ignore.write_text(old + "\ncleaned_retail.csv\n")

print("\nDONE! charts folder, eda_summary.txt aur cleaned_retail.csv ban gaye.")
