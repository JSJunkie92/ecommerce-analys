from .metrics import (
    compute_revenue, compute_aov, top_categories,
    revenue_by_city, revenue_by_category, monthly_revenue
)


class EcommerceAnalyzer:
    """Samlar vanliga analyser av e-handelsförsäljningen."""

    def __init__(self, data):
        self.data = data.copy()

    def summary(self):
        return {
            "total_revenue": compute_revenue(self.data),
            "total_units": int(self.data["units"].sum()),
            "number_of_orders": int(self.data["order_id"].nunique()),
            "aov": compute_aov(self.data),
        }

    def best_categories(self, n=3):
        return top_categories(self.data, n)

    def cities(self):
        return revenue_by_city(self.data)

    def categories(self):
        return revenue_by_category(self.data)

    def months(self):
        return monthly_revenue(self.data)
