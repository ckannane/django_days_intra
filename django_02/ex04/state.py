import sys

def main():

    states = {
        "Oregon": "OR",
        "Alabama": "AL",
        "New Jersey": "NJ",
        "Colorado": "CO"
    }

    capital_cities = {
        "OR": "Salem",
        "AL": "Montgomery",
        "NJ": "Trenton",
        "CO": "Denver",
    }

    if len(sys.argv) != 2:
        return

    capital = sys.argv[1]

    for abbr, city in capital_cities.items():
        if city == capital:

            for state, state_abbr in states.items():
                if state_abbr == abbr:
                    print(state)
                    return

    print("Unknown capital city")


if __name__ == "__main__":
    main()
