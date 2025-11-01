import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt


def count_by_year_and_activity(file_path):
    """
    Reads the CSV and counts registrations per (year, business activity)
    Returns a dictionary: {year: {activity: count}}
    """
    data = {}

    with open(file_path, newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            date_str = (row.get("CompanyRegistrationdate_date") or "").strip()
            activity = (row.get("CompanyIndustrialClassification") or "").strip()

            if not date_str or not activity:
                continue

            try:
                date_obj = datetime.strptime(date_str, "%Y-%m-%d")
                year = date_obj.year
            except ValueError:
                continue

            if year not in data:
                data[year] = {}
            data[year][activity] = data[year].get(activity, 0) + 1

    return data


def get_top_activities(data, last_n_years=10, top_n=5):
    """
    From the data, find the top N activities across the last N years.
    """
    if not data:
        return []

    max_year = max(data.keys())
    years = [y for y in range(max_year - last_n_years + 1, max_year + 1) if y in data]

    totals = {}
    for year in years:
        for act, count in data[year].items():
            totals[act] = totals.get(act, 0) + count

    sorted_acts = sorted(totals.items(), key=lambda x: x[1], reverse=True)
    return [a[0] for a in sorted_acts[:top_n]], years


def plot_grouped_bar(data, activities, years, output_path):
    """
    Plots a grouped bar chart.
    """
    plt.figure(figsize=(12, 6))
    width = 0.15
    x_indexes = range(len(years))

    for i, act in enumerate(activities):
        counts = [data.get(y, {}).get(act, 0) for y in years]
        plt.bar([x + i * width for x in x_indexes], counts, width=width, label=act)

    plt.xlabel("Year of Registration")
    plt.ylabel("Number of Companies Registered")
    plt.title("Top 5 Business Activities - Last 10 Years")
    plt.xticks([x + width * 2 for x in x_indexes], years)
    plt.legend()
    plt.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    plt.close()

    print(f"✅ Grouped bar plot saved to {output_path}")


def execute():
    data_file = os.path.join("data", "company_master_maharashtra.csv")
    output_file = os.path.join("outputs", "grouped_bar_activity_year.png")

    if not os.path.exists(data_file):
        print(f"❌ Data file not found: {data_file}")
        return

    print("🔹 Reading data for grouped bar plot...")
    data = count_by_year_and_activity(data_file)
    activities, years = get_top_activities(data)

    if not activities or not years:
        print("❌ Not enough data to plot.")
        return

    plot_grouped_bar(data, activities, years, output_file)


if __name__ == "__main__":
    execute()
