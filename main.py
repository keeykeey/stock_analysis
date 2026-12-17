from dotenv import load_dotenv
from db import constant
from repository import repository

def main():
    load_dotenv()
    brands = repository.brand_by_sec17_and_market(constant.Section17Code.FOODS, constant.MarketCode.PRIME)
    print("Brands")
    for b in brands:
        print(f"  {b['code']}: {b['name']}")
        eh = repository.eh(b['code'], 10)
        for e in eh:
            print(f"    date: {e['target_date']}, adj_c: {e['adj_c']}")


if __name__ == "__main__":
    main()