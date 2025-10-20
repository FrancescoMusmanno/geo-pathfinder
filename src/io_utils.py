import csv
import os


def read_coordinates(file_path):
    """
    Read coordinates from a CSV file and return a list of dicts.
    Each dict contains: name, lat, lon
    """
    coordinates = []
    with open(file_path, mode="r", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            coordinates.append({
                "name": row["name"],
                "lat": float(row["latitude"]),
                "lon": float(row["longitude"])
            })
    return coordinates


def write_csv_header(file_path, header):
    """Create or overwrite a CSV file and write the header row."""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)


def append_csv_row(file_path, row):
    """Append a single row to a CSV file."""
    with open(file_path, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(row)
