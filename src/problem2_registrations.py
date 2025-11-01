import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt


def count_registrations_by_year(file_path):
    """
    Reads the CSV and counts the number of company registrations per year.
    Returns a dictionary: {year: count}
    """
    year_counts = {}

    with open(file_path, newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            # Safe access to the date column
            date_str = (row.get("CompanyRegistrationdate_date") or "").strip()
            if not date_str:
                continue

            try:
                # Your data format is YYYY-MM-DD
                date_obj = datetime.strptime(date_str, "%Y-%m-%d")
                year = date_obj.year
            except ValueError:
                # Skip rows with invalid date formats
                continue

            # Count per year
            year_counts[year] = year_counts.get(year, 0) + 1

    return year_counts


def plot_registrations_by_year(year_counts, output_path):
    """
    Plots a bar chart showing company registrations by year.
    """
    years = sorted(year_counts.keys())
    counts = [year_counts[y] for y in years]

    plt.figure(figsize=(10, 6))
    plt.bar(years, counts, color="lightgreen", edgecolor="black")
    plt.title("Company Registrations by Year - Maharashtra")
    plt.xlabel("Year of Registration")
    plt.ylabel("Number of Companies Registered")
    plt.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    plt.close()

    print(f"✅ Bar plot saved to {output_path}")


if __name__ == "__main__":
    data_file = os.path.join("data", "company_master_maharashtra.csv")
    output_file = os.path.join("outputs", "registrations_by_year.png")

    if os.path.exists(data_file):
        print("🔹 Generating bar plot of company registrations by year...")
        year_counts = count_registrations_by_year(data_file)
        plot_registrations_by_year(year_counts, output_file)
    else:
        print(f"❌ Data file not found: {data_file}")

