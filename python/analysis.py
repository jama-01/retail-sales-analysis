import pandas as pd
import seaborn as sns
from pathlib import Path
import matplotlib.pyplot as plt


# path to the sorted csv file data
BASE_DIR = Path(__file__).resolve().parent.parent
path_analisis = BASE_DIR / "data" / "processed"
output_graph_path = BASE_DIR / "data" / "plot"
output_graph_path.mkdir(exist_ok=True)

# loading data set from the select file in padas dataframe
datasets = {}
for file in path_analisis.glob("*.csv"):
    name = file.stem
    df = pd.read_csv(file)
    datasets[name] = df

# reading the file monthly_sales from the data set
df = datasets["monthly_sales"]
df["month"] = pd.to_datetime(df["month"])
df = df.sort_values("month")

# creating a graphique for the select dataset with 2 axis
fig, ax1 = plt.subplots()

# first axis for revenue
sns.lineplot(
    data=df,
    x="month",
    y="total_revenue",
    ax=ax1,
    color="orange",

)
ax1.set_xlabel("Month")
ax1.set_ylabel("Revenue", color="orange")
ax1.tick_params(axis="y", labelcolor="orange")

# second axis for orders
ax2 = ax1.twinx()

sns.lineplot(
    data=df,
    x="month",
    y="num_orders",
    ax=ax2,
    color="blue",

)
ax2.set_ylabel("Number of Orders", color="blue")
ax2.tick_params(axis="y", labelcolor="blue")

line1 = ax1.lines[0]
line2 = ax2.lines[0]
ax1.legend([line1, line2], ["Revenue", "Orders"], loc="upper left")


plt.title("Monthly Revenue and Orders Trend")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(output_graph_path / "monthly_sales.png", dpi=300)

# loading the data set product revenue
df = datasets["product_revenue"]
df = df.sort_values(by="total_revenue", ascending=False).head(10)

# creating the barplot graphique for product revenue
plt.figure()
sns.barplot(
    data=df,
    x="total_revenue",
    y="product",
    palette="Blues_r",

)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Total Revenue (€)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(output_graph_path / "top_product.png", dpi=300)

df = datasets["country_analysis"]
df = df.sort_values(by="total_revenue", ascending=False).head(10)

plt.figure()
sns.barplot(
    data=df,
    x="total_revenue",
    y="country",
    palette="Blues_r",
)

plt.title("top 10 Country by Revenue")
plt.xlabel("Total Revenue (€)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(output_graph_path / "top_country.png", dpi=300)

# creating barplot for product revenue without UK

df = datasets["country_analysis"]
df = df[df["country"] != "United Kingdom"]
df = df.sort_values(by="total_revenue", ascending=False).head(10)


plt.figure()
sns.barplot(
    data=df,
    x="total_revenue",
    y="country",
    palette="Blues_r",
)

plt.title("top 10 Country by Revenue without the UK")
plt.xlabel("Total Revenue (€)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(output_graph_path / "top_country_without_UK.png", dpi=300)

# global kpi analysis

df = datasets["global_kpis"]

total_revenu = df["total_revenue"][0]
total_orders = df["total_orders"][0]
avg_order_value = df["avg_order_value"][0]

print(
    f"=== GLOBAL KPIs === \n Total Revenue :{total_revenu:.2f} € \n Total Orders : {total_orders} \n Average Order Value :{avg_order_value}")

# customer analysis graph

df = datasets["customer_analysis"]
df = df.sort_values(by="total_revenue", ascending=False).head(10)
df["customerid"] = df["customerid"].astype(str)

plt.figure(figsize=(12, 8))
sns.barplot(
    data=df,
    x="total_revenue",
    y="customerid",
)
plt.title("Top 10 Customer by Revenue ")
plt.xlabel("Total Revenue (€)")
plt.ylabel("Customer ID")
plt.yticks(fontsize=8)
plt.tight_layout()
plt.savefig(output_graph_path / "top_10_customer_by_revenue.png", dpi=300)

df = datasets["customer_analysis"]
df = df.sort_values(by="total_revenue", ascending=False)

plt.figure()
sns.scatterplot(
    data=df,
    x="num_orders",
    y="total_revenue"
)
plt.title("top 10 Customer by Number of Order")
plt.xlabel("Number of Order")
plt.ylabel("Total Revenue (€)")
plt.tight_layout()
plt.savefig(output_graph_path / "top_customer_by_order.png", dpi=300)
