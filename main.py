import os
from dotenv import load_dotenv
from psycopg.rows import dict_row
from db import db, constant
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from repository import repository

def main():
    load_dotenv()
    rows = repository.eh("13330", 10)
    df = pd.DataFrame(rows)
    print(df.head())


if __name__ == "__main__":
    main()