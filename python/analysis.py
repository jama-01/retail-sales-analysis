import pandas as pd
import seaborn as sns
from pathlib import Path
import matplotlib.pyplot as plt


# Define base paths for the project
BASE_DIR = Path(__file__).resolve().parent.parent
PATH_ANALYSIS = BASE_DIR / "data" / "processed"
OUTPUT_GRAPH_PATH = BASE_DIR / "data" / "plot"
OUTPUT_GRAPH_PATH.mkdir(exist_ok=True)


# Load all CSV files from the processed data folder into a dictionary
# Key = file name, Value = pandas DataFrame
def load_datasets(path_analysis):
    datasets = {}

    for file in path_analysis.glob("*.csv"):
        name = file.stem
        df = pd.read_csv(file)
        datasets[name] = df

    return datasets


# Plot monthly revenue and number of orders on two axes
def plot_monthly_sales(datasets, output_graph_path):
    df_monthly = datasets["monthly_sales"].copy()

    # Convert month column to datetime and sort
    df_monthly["month"] = pd.to_datetime(df_monthly["month"])
    df_monthly = df_monthly.sort_values("month")

    fig, ax1 = plt.subplots()

    # First axis: revenue
    sns.lineplot(
        data=df_monthly,
        x="month",
        y="total_revenue",
        ax=ax1,
        color="orange",
    )

    ax1.set_xlabel("Month")
    ax1.set_ylabel("Revenue", color="orange")
    ax1.tick_params(axis="y", labelcolor="orange")

    # Second axis: number of orders
    ax2 = ax1.twinx()

    sns.lineplot(
        data=df_monthly,
        x="month",
        y="num_orders",
        ax=ax2,
        color="blue",
    )

    ax2.set_ylabel("Number of Orders", color="blue")
    ax2.tick_params(axis="y", labelcolor="blue")

    # Create custom legend
    line1 = ax1.lines[0]
    line2 = ax2.lines[0]
    ax1.legend([line1, line2], ["Revenue", "Orders"], loc="upper left")

    plt.title("Monthly Revenue and Orders Trend")
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Save the figure
    plt.savefig(output_graph_path / "monthly_sales.png", dpi=300)
    plt.close()


# Plot top N products by revenue
def plot_product_revenue(datasets, output_graph_path, top_n=10):
    df_product = datasets["product_revenue"].copy()

    # Sort products by revenue and keep top N
    df_product = df_product.sort_values(
        by="total_revenue",
        ascending=False
    ).head(top_n)

    plt.figure()

    sns.barplot(
        data=df_product,
        x="total_revenue",
        y="product",
        palette="Blues_r",
    )

    plt.title(f"Top {top_n} Products by Revenue")
    plt.xlabel("Total Revenue (€)")
    plt.ylabel("Product")
    plt.tight_layout()

    plt.savefig(output_graph_path / "top_product.png", dpi=300)
    plt.close()


# Plot top N countries by revenue
def plot_country_revenue(datasets, output_graph_path, top_n=10):
    df_country = datasets["country_analysis"].copy()

    df_country = df_country.sort_values(
        by="total_revenue",
        ascending=False
    ).head(top_n)

    plt.figure()

    sns.barplot(
        data=df_country,
        x="total_revenue",
        y="country",
        palette="Blues_r",
    )

    plt.title(f"Top {top_n} Countries by Revenue")
    plt.xlabel("Total Revenue (€)")
    plt.ylabel("Country")
    plt.tight_layout()

    plt.savefig(output_graph_path / "top_country.png", dpi=300)
    plt.close()


# Plot top N countries excluding United Kingdom
def plot_country_revenue_without_uk(datasets, output_graph_path, top_n=10):
    df_country = datasets["country_analysis"].copy()

    # Filter out UK
    df_country = df_country[df_country["country"] != "United Kingdom"]

    df_country = df_country.sort_values(
        by="total_revenue",
        ascending=False
    ).head(top_n)

    plt.figure()

    sns.barplot(
        data=df_country,
        x="total_revenue",
        y="country",
        palette="Blues_r",
    )

    plt.title(f"Top {top_n} Countries by Revenue Excluding UK")
    plt.xlabel("Total Revenue (€)")
    plt.ylabel("Country")
    plt.tight_layout()

    plt.savefig(output_graph_path / "top_country_without_uk.png", dpi=300)
    plt.close()


# Print key business KPIs in the console
def print_global_kpis(datasets):
    df_kpis = datasets["global_kpis"]

    total_revenue = df_kpis["total_revenue"][0]
    total_orders = df_kpis["total_orders"][0]
    avg_order_value = df_kpis["avg_order_value"][0]

    print(
        f"""
=== GLOBAL KPIs ===
Total Revenue: {total_revenue:.2f} €
Total Orders: {total_orders}
Average Order Value: {avg_order_value:.2f} €
"""
    )


# Plot top N customers by revenue
def plot_customer_revenue(datasets, output_graph_path, top_n=10):
    df_customer = datasets["customer_analysis"].copy()

    df_customer = df_customer.sort_values(
        by="total_revenue",
        ascending=False
    ).head(top_n)

    # Convert customer ID to string for better display
    df_customer["customerid"] = df_customer["customerid"].astype(str)

    plt.figure(figsize=(12, 8))

    sns.barplot(
        data=df_customer,
        x="total_revenue",
        y="customerid",
        palette="Blues_r",
    )

    plt.title(f"Top {top_n} Customers by Revenue")
    plt.xlabel("Total Revenue (€)")
    plt.ylabel("Customer ID")
    plt.yticks(fontsize=8)
    plt.tight_layout()

    plt.savefig(output_graph_path / "top_10_customer_by_revenue.png", dpi=300)
    plt.close()


# Plot relationship between number of orders and revenue
def plot_customer_orders_vs_revenue(datasets, output_graph_path):
    df_customer = datasets["customer_analysis"].copy()

    plt.figure()

    sns.scatterplot(
        data=df_customer,
        x="num_orders",
        y="total_revenue",
    )

    plt.title("Customer Revenue vs Number of Orders")
    plt.xlabel("Number of Orders")
    plt.ylabel("Total Revenue (€)")
    plt.tight_layout()

    plt.savefig(output_graph_path / "top_customer_by_order.png", dpi=300)
    plt.close()


# Main function that orchestrates the execution of the script
def main():
    # Load all datasets
    datasets = load_datasets(PATH_ANALYSIS)

    # Generate all plots and outputs
    plot_monthly_sales(datasets, OUTPUT_GRAPH_PATH)
    plot_product_revenue(datasets, OUTPUT_GRAPH_PATH, top_n=10)
    plot_country_revenue(datasets, OUTPUT_GRAPH_PATH, top_n=10)
    plot_country_revenue_without_uk(datasets, OUTPUT_GRAPH_PATH, top_n=10)
    print_global_kpis(datasets)
    plot_customer_revenue(datasets, OUTPUT_GRAPH_PATH, top_n=10)
    plot_customer_orders_vs_revenue(datasets, OUTPUT_GRAPH_PATH)


# Entry point of the script
if __name__ == "__main__":
    main()
