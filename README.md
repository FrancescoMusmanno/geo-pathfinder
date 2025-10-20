# 🌍 Geo-Pathfinder

**Geo-Pathfinder** is a Python-based research tool designed to compute the pairwise *road network distances* and *travel times* between geographic coordinates using the **OpenStreetMap Routing API (OSRM)**.  
It provides a reproducible, data-driven foundation for spatial analysis, transport optimization, and geospatial modeling.

---

## 🧭 Overview
Geo-Pathfinder processes a set of latitude/longitude coordinates supplied via a CSV file and computes all possible **A→B** route combinations (excluding self-pairs).  
For each pair, it queries the **OSRM public routing service** to extract:

- 🚗 **Driving distance** (in meters)  
- ⏱️ **Estimated travel duration** (in seconds)

The results are exported into two structured CSV files:

- `distances.csv` — all pairwise distances in meters  
- `durations.csv` — all pairwise durations in seconds  

This workflow enables high-resolution geospatial comparisons across multiple sites, supporting research domains such as:

- Geographic Information Science (GIS)
- Mobility and transport network analysis
- Route optimization and accessibility modeling
- Urban planning and spatial data mining

---

## 🏗️ Project Structure
```
geo_pathfinder/
│
├── data/
│ ├── coordinates.csv # input coordinates file
│ ├── distances.csv # generated pairwise distances
│ └── durations.csv # generated pairwise durations
│
├── src/
│ ├── osrm_client.py # OSRM API interaction module
│ ├── io_utils.py # CSV I/O utilities
│ └── main.py # main orchestration script
│
├── requirements.txt
└── README.md
```

---

## 📄 Input Format

The input CSV must be located at `data/coordinates.csv` and contain the following columns:

```csv
name,latitude,longitude
A,38.1089,15.6419
B,38.1035,15.6364
C,38.2001,15.5502
```
Each row defines a point by its label (name) and geographic coordinates (latitude, longitude).

---

## 🚀 Getting Started
### Clone the Repository
```bash
git clone https://github.com/FrancescoMusmanno/geo-pathfinder.git
```
### Install Dependencies
Navigate to the project directory and install the required Python packages:
```bash
pip install -r requirements.txt
```
### Run the Tool
Execute the main script to compute pairwise distances and durations:
```bash
python src/main.py
```
During execution, the system will:
- Load all input coordinates
- Generate all possible pairwise combinations
- Query the OSRM routing engine
- Save distance and duration results to CSV

Sample console output:
```less
🚀 Starting Geo Pathfinder...
✅ Loaded 3 coordinates from data/coordinates.csv
🔄 Processing 6 route combinations...
✅ A → B: 782.2 m | 43.3 s
✅ A → C: 11253.5 m | 740.2 s
🏁 All routes processed successfully.
📁 Output saved in:
 - data/distances.csv
 - data/durations.csv
```

---

## 📊 Output Format
The output CSV files `distances.csv` and `durations.csv` will have the following structure:
```csv
from,to,distance_meters
A,B,782.2
A,C,11253.5
B,A,790.1
B,C,10500.3
C,A,11320.4
C,B,10480.7
```
```csv
from,to,duration_seconds
A,B,43.3
A,C,740.2
B,A,45.0
B,C,680.5
C,A,750.1
C,B,670.2
```
Each row represents a route from point A to point B with the corresponding distance or duration.

---

## 🔬 Methodology
Geo-Pathfinder leverages the Open Source Routing Machine (OSRM) — a high-performance routing engine based on OpenStreetMap data — to compute travel metrics along real-world road networks.

For each coordinate pair (A, B):
1. The application sends an HTTP GET request to: 
    ```
    http://router.project-osrm.org/route/v1/driving/{lonA},{latA};{lonB},{latB}?overview=false
    ```
2. The OSRM server processes the request and returns a JSON response containing route details.
3. The JSON response is parsed to extract:
   - `routes[0].distance` — total route length (meters)
   - `routes[0].duration` — total travel time (seconds)

The process yields a complete pairwise distance-time matrix, which can be integrated into GIS pipelines or used for statistical analysis.

---

## 🌐 External References

- **[OpenStreetMap Project](https://www.openstreetmap.org)**  
  The foundational open geographic data source powering the routing computation.  

- **[OSRM (Open Source Routing Machine)](http://project-osrm.org/)**  
  The high-performance routing backend used to calculate driving distances and durations.  

- **[OSRM HTTP API Documentation](https://project-osrm.org/docs/v5.24.0/api/)**  
  Official API reference describing supported routing profiles, query parameters, and usage guidelines.
