"""Unit tests for the Haversine route optimizer."""

import unittest

from route_optimizer import GeoStop, build_distance_matrix, haversine_km, optimize_route


class TestRouteOptimizer(unittest.TestCase):
    def test_haversine_zero_for_same_point(self) -> None:
        quarteira = GeoStop("DEPOT", 37.0695, -8.1006)
        self.assertAlmostEqual(haversine_km(quarteira, quarteira), 0.0, places=5)

    def test_nearest_neighbor_orders_closer_stop_first(self) -> None:
        depot = GeoStop("QUARTEIRA", 37.0695, -8.1006)
        far = GeoStop("LISBON", 38.7223, -9.1393)
        near = GeoStop("FARO", 37.0194, -7.9304)

        plan = optimize_route(depot, [far, near], avg_speed_kmh=60.0, round_trip=True)

        self.assertEqual(plan.ordered_stops, ["QUARTEIRA", "FARO", "LISBON", "QUARTEIRA"])
        self.assertGreater(plan.total_distance_km, 400.0)
        self.assertGreater(plan.estimated_minutes, 400.0)

    def test_distance_matrix_is_symmetric(self) -> None:
        a = GeoStop("A", 37.0695, -8.1006)
        b = GeoStop("B", 37.0194, -7.9304)
        matrix = build_distance_matrix([a, b])
        self.assertEqual(matrix["A"]["B"], matrix["B"]["A"])
        self.assertEqual(matrix["A"]["A"], 0.0)

    def test_rejects_non_positive_speed(self) -> None:
        depot = GeoStop("D", 0.0, 0.0)
        with self.assertRaises(ValueError):
            optimize_route(depot, [], avg_speed_kmh=0.0)


if __name__ == "__main__":
    unittest.main()
