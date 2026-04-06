import pytest
from app.strategies.nearest_neighbour_strategy import NearestNeighbourStrategy

# Helper function to create fake matches
def fake_match(id, date, lat, lon):
    return {
        "id": id,
        "kickoff": date,
        "city": {
            "id": f"city-{id}",
            "name": f"City {id}",
            "latitude": lat,
            "longitude": lon
        },
        "homeTeam": {"id": f"team-{id}", "name": f"Home {id}"},
        "awayTeam": {"id": f"team-{id}", "name": f"Away {id}"},
        "group": "A",
        "matchDay": 1,
        "ticketPrice": 100.0
    }

class TestNearestNeighbourStrategy:
    """
    NearestNeighbourStrategyTest — unit tests for NearestNeighbourStrategy
    """

    def setup_method(self):
        self.strategy = NearestNeighbourStrategy()

    def test_happy_path_returns_valid_route(self):
        """Should return a valid route for multiple matches (happy path)"""
        # Arrange: multiple matches across different cities and dates
        matches = [
            fake_match("1", "2026-01-01T15:00:00", 0, 0),
            fake_match("2", "2026-01-02T15:00:00", 0, 1),
            fake_match("3", "2026-01-03T15:00:00", 1, 1),
        ]

        # Act
        route = self.strategy.optimise(matches)

        # Assert
        assert route["strategy"] == "nearest-neighbour"
        assert len(route["matches"]) == 3
        assert route["totalDistance"] > 0

    def test_empty_matches_returns_empty_route(self):
        """Should return an empty route for empty matches"""
        # Act
        route = self.strategy.optimise([])

        # Assert
        assert route["matches"] == []
        assert route.get("totalDistance", 0) == 0

    def test_single_match_returns_zero_distance(self):
        """Should return zero distance for a single match"""
        # Arrange: single match
        matches = [fake_match("1", "2026-01-01T15:00:00", 0, 0)]

        # Act
        route = self.strategy.optimise(matches)

        # Assert
        assert len(route["matches"]) == 1
        assert route["totalDistance"] == 0