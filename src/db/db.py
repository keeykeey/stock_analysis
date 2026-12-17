import os
import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row
from datetime import datetime, timedelta


def get_conn() -> psycopg.Connection:
    return psycopg.connect(
        host=os.environ.get("DB_HOST", "db"),
        port=os.environ.get("DB_PORT", "5432"),
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )


def execute_query(query: str, param: tuple):
    with get_conn() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(query, param)
            rows = cur.fetchall()
            return rows


class QueryBuilder:
    def brand_by_sec17():
        return """
            SELECT b.code as code, b.co_name as name, b.sec_17_code as sec_17_code, sc.label as scale, m.label as market
            FROM brand b
            JOIN scale_cat sc ON b.scale_cat = sc.code
            JOIN market m ON b.market_code = m.code
            WHERE b.sec_17_code = %s
        """

    def brand_by_sec17_and_market():
        return """
            SELECT b.code as code, b.co_name as name, b.sec_17_code as sec_17_code, sc.label as scale, m.label as market
            FROM brand b
            JOIN scale_cat sc ON b.scale_cat = sc.code
            JOIN market m ON b.market_code = m.code
            WHERE b.sec_17_code = %s
            AND b.market_code = %s
        """


    def eh_of_a_brand():
        return """
            SELECT eh.target_date, eh.adj_c
            FROM equity_history eh
            WHERE eh.code = %s
            AND eh.target_date BETWEEN %s and %s
        """
