import re
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from typing import Dict, Optional


def extract_revenue_numbers(text: str) -> Dict[str, float]:
    """Extract revenue/dollar figures and their labels from text."""
    pattern = r'(\$[\d,]+(?:\.\d+)?(?:\s*(?:million|billion|M|B))?)'
    matches = re.findall(pattern, text)

    results = {}
    for i, match in enumerate(matches):
        # Try to find a label before the dollar amount
        label = f"Value {i + 1}"
        results[label] = match

    return results


def generate_revenue_plot(values: Dict[str, float]) -> Optional[str]:
    """Generate a bar chart from extracted revenue values. Returns the file path or None."""
    if not values:
        return None

    os.makedirs("plots", exist_ok=True)
    plot_path = "plots/revenue_chart.png"

    labels = list(values.keys())
    amounts = []
    for v in values.values():
        # Parse dollar string to numeric
        num_str = v.replace("$", "").replace(",", "").strip()
        multiplier = 1
        if "billion" in num_str.lower() or num_str.endswith("B"):
            multiplier = 1_000_000_000
            num_str = re.sub(r'[bBillion\s]', '', num_str)
        elif "million" in num_str.lower() or num_str.endswith("M"):
            multiplier = 1_000_000
            num_str = re.sub(r'[mMillion\s]', '', num_str)
        try:
            amounts.append(float(num_str) * multiplier)
        except ValueError:
            amounts.append(0)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(labels, amounts, color="#4A90D9")
    ax.set_title("Revenue Figures")
    ax.set_ylabel("Amount ($)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(plot_path)
    plt.close(fig)

    return plot_path