from db import db
from datetime import datetime, timedelta


def eh(code: str, daybefore: int):
    today = datetime.today()
    start = today - timedelta(days=daybefore)
    rows = db.execute_query(db.QueryBuilder.eh_of_a_brand(), (code, start, today))
    return rows


def brand_by_group(sec17_code: str):
    rows = db.execute_query(db.QueryBuilder.brand_by_sec17(), (sec17_code,))
    return rows


def brand_by_sec17_and_market(sec17_code: str, market_code: str):
    rows = db.execute_query(db.QueryBuilder.brand_by_sec17_and_market(), (sec17_code, market_code,))
    return rows
