import sys

def main():
    if len(sys.argv) != 2 or ",," in sys.argv[1]:
        return

    states = {
        "Oregon": "OR",
        "Alabama": "AL",
        "New Jersey": "NJ",
        "Colorado": "CO"
    }

    capitals = {
        "OR": "Salem",
        "AL": "Montgomery",
        "NJ": "Trenton",
        "CO": "Denver",
    }

    inputs = sys.argv[1].split(",")

    for item in inputs:
        name = item.strip()
        if not name:
            continue

        found = False

        for state in states:
            if name.lower() == state.lower():
                print(f"{capitals[states[state]]} is the capital of {state}")
                found = True
                break

        if not found:
            for code in capitals:
                if name.lower() == capitals[code].lower():
                    for state in states:
                        if states[state] == code:
                            print(f"{capitals[code]} is the capital of {state}")
                            found = True
                            break

        if not found:
            print(f"{name} is neither a capital city nor a state")


if __name__ == "__main__":
    main()