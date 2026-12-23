"""Haversine distance matrix and nearest-neighbor delivery route optimizer."""

from __future__ import annotations

from dataclasses import dataclass
import math


EARTH_RADIUS_KM = 6371.0088


@dataclass(frozen=True)
class GeoStop:
    """A geographic stop with coordinates in decimal degrees."""

    stop_id: str
    lat: float
    lon: float


@dataclass(frozen=True)
class RoutePlan:
    """Ordered route plan with total distance and ETA in minutes."""

    ordered_stops: list[str]
    total_distance_km: float
    estimated_minutes: float


def haversine_km(a: GeoStop, b: GeoStop) -> float:
    """Compute great-circle distance between two points using Haversine formula."""
    lat1, lon1 = math.radians(a.lat), math.radians(a.lon)
    lat2, lon2 = math.radians(b.lat), math.radians(b.lon)
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * EARTH_RADIUS_KM * math.asin(min(1.0, math.sqrt(h)))


def optimize_route(
    depot: GeoStop,
    stops: list[GeoStop],
    avg_speed_kmh: float = 40.0,
    round_trip: bool = True,
) -> RoutePlan:
    """Order stops greedily via nearest-neighbor heuristic starting from depot."""
    if avg_speed_kmh <= 0:
        raise ValueError("avg_speed_kmh must be positive")
    if not stops:
        return RoutePlan(ordered_stops=[depot.stop_id], total_distance_km=0.0, estimated_minutes=0.0)

    remaining = list(stops)
    current = depot
    ordered = [depot.stop_id]
    total_km = 0.0

    while remaining:
        next_idx = min(range(len(remaining)), key=lambda i: haversine_km(current, remaining[i]))
        nxt = remaining.pop(next_idx)
        total_km += haversine_km(current, nxt)
        ordered.append(nxt.stop_id)
        current = nxt

    if round_trip:
        total_km += haversine_km(current, depot)
        ordered.append(depot.stop_id)

    total_km = round(total_km, 3)
    eta_minutes = round((total_km / avg_speed_kmh) * 60.0, 2)
    return RoutePlan(ordered_stops=ordered, total_distance_km=total_km, estimated_minutes=eta_minutes)


def build_distance_matrix(stops: list[GeoStop]) -> dict[str, dict[str, float]]:
    """Build pairwise Haversine distance matrix rounded to 3 decimal places."""
    return {
        origin.stop_id: {
            dest.stop_id: round(haversine_km(origin, dest), 3)
            for dest in stops
        }
        for origin in stops
    }
