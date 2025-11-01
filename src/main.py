"""
Company Master Data - Maharashtra
Problem 1: Histogram of Authorized Capital

Pure Python version (no pandas/numpy)
Uses csv.DictReader and matplotlib
"""

import csv
import os
import matplotlib.pyplot as plt

# ======================
# Constants
# ======================

DATA_FILE = os.path.join("data", "company_master_maharashtra.csv")
OUTPUT_FILE = os.path.join("outputs", "authorized_cap_histogram.png")

AUTHORIZED_CAP_FIELD = "AUTHORIZED_CAP"

CAP_RANGES = {
    "<= 1L": (0, 1_00_000),
    "1L to 10L": (1_00_001, 10_00_000),
    "10L to 1Cr": (10_00_001, 1_00_00_000),
    "1Cr to 10Cr": (1_00_00_001, 10_00_00_000),
    "> 10Cr": (10_00_00_001, float("inf")),
}


# ======================
# Functions
# ======================

def read_data(file_path):
    """
    Read CSV file and yield each row as a dictionary.
    """
    with open(file_path, newline="", encoding="utf-8") as csv_file:
        matches_reader = csv.DictReader(csv_file)
        for match in matches_reader:
            yield match


def categorize_authorized_cap(file_path):
    """
    Categorize each company based on its authorized capital.
    Returns a dictionary with counts for each range.
    """
    range_counts = {key: 0 for key in CAP_RANGES}

    for match in read_data(file_path):
        cap_str = match.get(AUTHORIZED_CAP_FIELD, "").strip()
        if not cap_str or not cap_str.replace(".", "").isdigit():
            continue

        try:
            cap_value = float(cap_str)
        except ValueError:
            continue

        for label, (low, high) in CAP_RANGES.items():
            if low <= cap_value <= high:
                range_counts[label] += 1
                break

    return range_counts


def plot_histogram(data_dict, output_path):
    """
    Plot histogram of authorized capital distribution.
    """
    labels = list(data_dict.keys())
    values = list(data_dict.values())

    plt.figure(figsize=(10, 6))
    plt.bar(labels, values, color="skyblue", edgecolor="black")
    plt.title("Histogram of Authorized Capital - Maharashtra")
    plt.xlabel("Authorized Capital Range")
    plt.ylabel("Number of Companies")
    plt.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    plt.close()

    print(f"✅ Histogram saved to {output_path}")


def execute():
    """
    Main execution function — reads data, categorizes, and plots.
    """
    if not os.path.exists(DATA_FILE):
        print(f"❌ Data file not found: {DATA_FILE}")
        return

    print("🔹 Reading data and categorizing authorized capital...")
    categorized_data = categorize_authorized_cap(DATA_FILE)

    print("🔹 Plotting histogram...")
    plot_histogram(categorized_data, OUTPUT_FILE)


# ======================
# Entry point
# ======================

if __name__ == "__main__":
    execute()
