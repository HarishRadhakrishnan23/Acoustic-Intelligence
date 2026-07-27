from pprint import pprint

from src.dataset.api import search_recordings


def main():
    print("=" * 60)
    print("XENO-CANTO API TEST")
    print("=" * 60)

    data = search_recordings('sp:"Corvus splendens"')
    
    print("\nResponse Type:")
    print(type(data))

    print("\nTop-level Keys:")
    pprint(list(data.keys()))

    print("\nEntire Response:")
    pprint(data)


if __name__ == "__main__":
    main()