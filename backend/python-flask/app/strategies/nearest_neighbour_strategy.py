from app.strategies.route_strategy import RouteStrategy, build_route
from app.utils.haversine import calculate_distance
from collections import defaultdict

class NearestNeighbourStrategy(RouteStrategy):
    """
    NearestNeighbourStrategy — smarter route optimisation using the nearest-neighbour heuristic.
    """

    def optimise(self, matches: list) -> dict:
        if not matches:
            return build_route([], 'nearest-neighbour')

        #Sort matches by kickoff datetime
        matches_sorted = sorted(matches, key=lambda m: m['kickoff'])

        #Group matches by date safely using a dictionary
        matches_by_date = defaultdict(list)
        for m in matches_sorted:
            date_str = m['kickoff'].split('T')[0]  # YYYY-MM-DD
            matches_by_date[date_str].append(m)

        #Convert dict to a list of lists in chronological order
        grouped_by_date = [matches_by_date[date] for date in sorted(matches_by_date.keys())]

        #Start route with the first match
        route = [grouped_by_date[0][0]]
        current_city = route[0]['city']

        #Process remaining day groups
        for day_group in grouped_by_date[1:]:
            if len(day_group) == 1:
                # Only one match that day → pick it
                route.append(day_group[0])
                current_city = day_group[0]['city']
            else:
                # Multiple matches - pick the one nearest to current city
                nearest = min(
                    day_group,
                    key=lambda m: calculate_distance(
                        current_city['latitude'], current_city['longitude'],
                        m['city']['latitude'], m['city']['longitude']
                    )
                )
                route.append(nearest)
                current_city = nearest['city']

        #Return optimised route using build_route helper
        return build_route(route, 'nearest-neighbour')