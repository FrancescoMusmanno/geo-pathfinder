import itertools
import os
from time import sleep

from io_utils import read_coordinates, write_csv_header, append_csv_row
from osrm_client import get_osrm_route

# ==============================
# Configuration constants
# ==============================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_FILE = os.path.join(BASE_DIR, "data", "coordinates.csv")
OUTPUT_DISTANCES = os.path.join(BASE_DIR, "data", "distances.csv")
OUTPUT_DURATIONS = os.path.join(BASE_DIR, "data", "durations.csv")


# ==============================
# Main process
# ==============================
def main():
    print("🚀 Starting Geo Pathfinder...")

    # Load coordinates
    coords = read_coordinates(INPUT_FILE)
    print(f"✅ Loaded {len(coords)} coordinates from {INPUT_FILE}")

    # Initialize output CSV files
    write_csv_header(OUTPUT_DISTANCES, ["from", "to", "distance_m"])
    write_csv_header(OUTPUT_DURATIONS, ["from", "to", "duration_s"])

    # Generate all possible (A, B) pairs, excluding identical ones
    pairs = list(itertools.permutations(coords, 2))
    print(f"🔄 Processing {len(pairs)} route combinations...")

    # For each pair, call OSRM API and save results
    for src, dst in pairs:
        try:
            distance, duration = get_osrm_route(src["lat"], src["lon"], dst["lat"], dst["lon"])

            if distance is None or duration is None:
                print(f"⚠️ No route found: {src['name']} → {dst['name']}")
                continue

            append_csv_row(OUTPUT_DISTANCES, [src["name"], dst["name"], round(distance, 2)])
            append_csv_row(OUTPUT_DURATIONS, [src["name"], dst["name"], round(duration, 2)])

            print(f"✅ {src['name']} → {dst['name']}: {distance:.1f} m | {duration:.1f} s")

            # Prevent rate-limit issues
            sleep(0.5)

        except Exception as e:
            print(f"❌ Error on {src['name']} → {dst['name']}: {e}")
            continue

    print("🏁 All routes processed successfully.")
    print(f"📁 Output saved in:\n - {OUTPUT_DISTANCES}\n - {OUTPUT_DURATIONS}")


if __name__ == "__main__":
    main()
