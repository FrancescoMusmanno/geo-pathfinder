import requests

PROFILE = "car"
OSRM_URL = f"http://router.project-osrm.org/route/v1/{PROFILE}"


def get_osrm_route(lat1, lon1, lat2, lon2):
    """
    Query OSRM public API for driving route between two points.
    Returns:
        (distance_m, duration_s) tuple
        or (None, None) if no route found
    """
    url = f"{OSRM_URL}/{lon1},{lat1};{lon2},{lat2}?overview=false"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    if "routes" not in data or not data["routes"]:
        return None, None

    route = data["routes"][0]
    return route["distance"], route["duration"]
