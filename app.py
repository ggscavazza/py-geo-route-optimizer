"""Flask 3 HTTP blueprint exposing the route optimizer API."""

from __future__ import annotations

from route_optimizer import GeoStop, build_distance_matrix, optimize_route

try:
    from flask import Blueprint, Flask, jsonify, request
except ImportError:  # pragma: no cover - allows domain tests without Flask installed
    Blueprint = None  # type: ignore[assignment]
    Flask = None  # type: ignore[assignment]
    jsonify = None  # type: ignore[assignment]
    request = None  # type: ignore[assignment]


def create_app() -> "Flask":
    """Create and configure the Flask 3 application."""
    if Flask is None or Blueprint is None:
        raise RuntimeError("Flask is not installed. Run: pip install flask")

    app = Flask(__name__)
    bp = Blueprint("routes", __name__, url_prefix="/api/v1")

    @bp.get("/health")
    def health():
        return jsonify({"status": "ok", "service": "py-geo-route-optimizer"})

    @bp.post("/optimize")
    def optimize():
        payload = request.get_json(silent=True) or {}
        depot_raw = payload.get("depot")
        stops_raw = payload.get("stops", [])
        avg_speed_kmh = float(payload.get("avg_speed_kmh", 40.0))
        round_trip = bool(payload.get("round_trip", True))

        if not isinstance(depot_raw, dict) or not isinstance(stops_raw, list):
            return jsonify({"error": "Invalid payload: depot object and stops list required"}), 400

        depot = GeoStop(
            stop_id=str(depot_raw["stop_id"]),
            lat=float(depot_raw["lat"]),
            lon=float(depot_raw["lon"]),
        )
        stops = [
            GeoStop(stop_id=str(s["stop_id"]), lat=float(s["lat"]), lon=float(s["lon"]))
            for s in stops_raw
        ]
        plan = optimize_route(depot, stops, avg_speed_kmh=avg_speed_kmh, round_trip=round_trip)
        return jsonify({
            "ordered_stops": plan.ordered_stops,
            "total_distance_km": plan.total_distance_km,
            "estimated_minutes": plan.estimated_minutes,
            "matrix": build_distance_matrix([depot, *stops]),
        })

    app.register_blueprint(bp)
    return app


if __name__ == "__main__":  # pragma: no cover
    create_app().run(host="0.0.0.0", port=5000)
