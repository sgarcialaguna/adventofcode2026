def calculate_distance(waypoints: str, program: str):
    distance = 0
    for next_waypoint in program:
        distance = waypoints.index(next_waypoint, distance + 1)
    return distance


def main():
    pass


if __name__ == "__main__":
    main()


def test_blah():
    waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

    assert calculate_distance(waypoints, "obbvb") == 16
    assert calculate_distance(waypoints, "roygbv") == 11
    assert calculate_distance(waypoints, "vbgyor") == 30
    assert calculate_distance(waypoints, "vvvvvv") == 35
