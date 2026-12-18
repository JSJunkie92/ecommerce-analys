import pandas as pd


def compute_revenue(data):
    """Räknar ut den totala intäkten i datasetet."""
    return float(data["revenue"].sum())


def compute_aov(data):
    """Räknar ut genomsnittligt ordervärde (AOV)."""
    order_count = data["order_id"].nunique()
    if order_count == 0:
        return 0.0
    return float(data["revenue"].sum() / order_count)


def top_categories(data, n=3):
    """Returnerar de n kategorier som har högst intäkt."""
    return (
        data.groupby("category", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
        .head(n)
        .reset_index(drop=True)
    )


def revenue_by_city(data):
    """Summerar intäkten per stad, från högst till lägst."""
    return (
        data.groupby("city", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
        .reset_index(drop=True)
    )


def revenue_by_category(data):
    """Summerar intäkten per produktkategori."""
    return (
        data.groupby("category", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
        .reset_index(drop=True)
    )


def monthly_revenue(data):
    """Summerar intäkten per månad."""
    monthly = data.copy()
    monthly["month"] = monthly["date"].dt.to_period("M").astype(str)
    return (
        monthly.groupby("month", as_index=False)["revenue"]
        .sum()
        .sort_values("month")
        .reset_index(drop=True)
    )
