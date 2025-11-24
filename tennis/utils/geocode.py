from typing import Optional, Tuple

try:
    from geopy.geocoders import Nominatim
    _geolocator = Nominatim(user_agent="tennis-betting")
except Exception:
    _geolocator = None


def geocode_city(city: str, country: str) -> Optional[Tuple[float, float]]:
    """Return (lat, lon) using Nominatim; returns None on failure."""
    if not _geolocator:
        return None
    try:
        location = _geolocator.geocode(f"{city}, {country}")
        if location:
            return (location.latitude, location.longitude)
    except Exception:
        return None
    return None
