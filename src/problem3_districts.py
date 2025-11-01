import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt

def extract_pincode(address):
    """
    Extracts the pincode from the end of the address (before '-India').
    Example address:
    "PUNE, Maharashtra, 411001-India" → returns "411001"
    """
    if not address or "-India" not in address:
        return None

    part = address.split("-India")[0]
    digits = "".join(ch for ch in part if ch.isdigit())

    # Take the last 6 digits (since pin codes are 6 digits)
    return digits[-6:] if len(digits) >= 6 else None


def load_pincode_to_district_map(file_path):
    """
    Reads a CSV file with two columns: Pincode, District
    Returns a dictionary mapping pincodes to districts.
    """
    pincode_map = {}
    with open(file_path, newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            pincode = row.get("Pincode", "").strip()
            district = row.get("District", "").strip()
            if pincode and district:
                pincode_map[pincode] = district
    return pincode_map


def count_registrations_by_district(data_file, pincode_map):
    """
    Counts the number of company registrations by district for 2015.
    """
    district_counts = {}

    with open(data_file, newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            date_str = (row.get("CompanyRegistrationdate_date") or "").strip()
            if not date_str:
                continue

            try:
                date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                continue

            # Only consider 2015
            if date_obj.year != 2015:
                continue

            address = (row.get("Registered_Office_Address") or "").strip()
            pincode = extract_pincode(address)
            if not pincode:
                continue

            district = pincode_map.get(pincode, "Unknown")
            district_counts[district] = district_counts.get(district, 0) + 1

    return district_counts


def plot_district_registrations(district_counts, output_path):
    """
    Plots a bar chart of the top districts by number of registrations in 2015.
    """
    # Sort and take top 10 districts
    sorted_items = sorted(district_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    districts = [item[0] for item in sorted_items]
    counts = [item[1] for item in sorted_items]

    plt.figure(figsize=(12, 6))
    plt.bar(districts, counts, color="skyblue", edgecolor="black")
    plt.title("Company Registrations by District (2015) - Maharashtra")
    plt.xlabel("District")
    plt.ylabel("Number of Companies")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    plt.close()

    print(f"✅ Bar plot saved to {output_path}")


def execute():
    data_file = os.path.join("data", "company_master_maharashtra.csv")
    pincode_file = os.path.join("data", "pincode_district.csv")
    output_file = os.path.join("outputs", "registrations_by_district_2015.png")

    if not os.path.exists(data_file):
        print(f"❌ Data file not found: {data_file}")
        return

    if not os.path.exists(pincode_file):
        print(f"❌ Missing: {pincode_file}")
        print("👉 Create a file with columns: Pincode, District")
        print("   Example:")
        print("   Pincode,District")
        print("   411001,Pune")
        print("   400001,Mumbai")
        print("   413401,Solapur")
        return

    print("🔹 Counting company registrations by district (2015)...")
    pincode_map = load_pincode_to_district_map(pincode_file)
    district_counts = count_registrations_by_district(data_file, pincode_map)
    plot_district_registrations(district_counts, output_file)


if __name__ == "__main__":
    execute()
