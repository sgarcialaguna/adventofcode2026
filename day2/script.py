from collections import Counter

WAYPOINTS = "roygbv"


def calculate_distance(program: str, current_letter="r"):
    distance = 0
    for next_waypoint in program:
        if WAYPOINTS.index(current_letter) < WAYPOINTS.index(next_waypoint):
            distance += WAYPOINTS.index(next_waypoint) - WAYPOINTS.index(current_letter)
        else:
            distance += (
                len(WAYPOINTS) - WAYPOINTS.index(current_letter)
            ) + WAYPOINTS.index(next_waypoint)
        current_letter = next_waypoint
    return distance


def rearrange_program(program: str):
    counter = Counter(program)
    new_program = ""
    while counter.total():
        current_letter = new_program[-1] if new_program else "r"
        farthest = max(
            [calculate_distance(key, current_letter) for key in counter if counter[key]]
        )
        new_letter = WAYPOINTS[
            (WAYPOINTS.index(current_letter) + farthest) % len(WAYPOINTS)
        ]
        counter[new_letter] -= 1
        new_program += new_letter
    return new_program


def main():
    program = "bobbvyororrybbyyyyvvbrobrborrbrybvbbryryrobbryvboyvyrbrbvbyryvvrrbrrybbryryyobrrvrvrbrbyoybbrryoroyvvyyyvyyyyyybyrrrbyvroryyybyyybbybyovyvyyryrrobryvryryyyrryrooyoborvyvrvryrrrryrbrrrybryvrrryryborvrvyvryobryrroroyrryoobvyborybryyoybryoybyrororbyorrbroybbrvybryyyoryryoyrroyorvryoyvyroorrrrobrvvrobvbryyobrobbryyybrrvybrrryryybovorrbryorbrorobbrbbyoybvooyvrvrbyobrrybyyoybrrvryvobborvbrbbybvryrbbrryyyorvoyorbrbyybbyrrbyobybvvobbbrorrbvvrrybbyobvvyvoybyyryorboyybrroorrbrrrbbyvbyrrbobybryvorryoyrrvrryrrrrbbvvryyrrvybbbyybbrbyyvoyyobryybvoyyyrbyvorryyrybvbbyyovyyyoovrobrbyooryybybbrbyryrbbrybyyvyyrrbrbbbbbybyrbroyyyobyrrrbvrbrrvvbboyrbyyrvbovrrrvryyrryybryyorrvyborbbyoyoyyyrvrryyybbyrvvorybryyvbobrbyyrrybybvobbyyryoyyybbyooryrovrrvbvvrovoybyvybyryyyvyrbyyyrobrbbyrybybboyyyrryovoyybrrrroyoyoybryybryrryrrborrrvvrbobrybrvrvvyyrrvobyryyyryborryyvybobryybvrbvvyyorrryvyybrobyyyryrbbrybrbbyrryybryrrvbroryyorrryyyoyvbovoybyvbryvbyvybbrbyrborrbbvryvorrbybbrvorbbyrrovrroybyrob"

    print(calculate_distance(program))

    print(calculate_distance(rearrange_program(program)))


if __name__ == "__main__":
    main()


def test_calculate_distance():
    assert calculate_distance("obbvb") == 16
    assert calculate_distance("roygbv") == 11
    assert calculate_distance("vbgyor") == 30
    assert calculate_distance("vvvvvv") == 35


def test_rearrange_program():
    assert rearrange_program("rybryb") == "rrbbyy"
    assert rearrange_program("vrvbvg") == "rvvvbg"
    assert calculate_distance(rearrange_program("groovyyoyo")) == 55
    assert calculate_distance(rearrange_program("roygbvroygbvroygbv")) == 103
