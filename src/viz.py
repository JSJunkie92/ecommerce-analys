import matplotlib.pyplot as plt


def plot_revenue_by_category(category_data):
    """Visar intäkt per kategori i ett stapeldiagram."""
    ordered = category_data.sort_values("revenue", ascending=True)
    plt.figure(figsize=(9, 5))
    plt.barh(ordered["category"], ordered["revenue"])
    plt.title("Intäkt per produktkategori")
    plt.xlabel("Intäkt (SEK)")
    plt.ylabel("Kategori")
    plt.tight_layout()
    plt.show()


def plot_monthly_revenue(month_data):
    """Visar hur intäkten utvecklats månad för månad."""
    plt.figure(figsize=(9, 5))
    plt.plot(month_data["month"], month_data["revenue"], marker="o")
    plt.title("Försäljning över tid")
    plt.xlabel("Månad")
    plt.ylabel("Intäkt (SEK)")
    plt.xticks(rotation=35)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()
