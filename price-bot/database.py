import os
import psycopg2
from dataclasses import dataclass
# Connect to the SQLite database

@dataclass
class DatabaseResposne:
    data: list
    rowcount: int

class Database:
    def __init__(self) -> None:
        self.host = os.getenv('POSTGRES_HOST')
        self.port = os.getenv('POSTGRES_PORT')
        self.db = os.getenv('POSTGRES_DB')
        self.user = os.getenv('POSTGRES_USER')
        self.password = os.getenv('POSTGRES_PASSWORD')
        self.connection_string = f"host={self.host} port={self.port} dbname={self.db} user={self.user} password={self.password}"

    def exec(self, query, params=None, silent=True):
        with psycopg2.connect(self.connection_string) as conn:
            with conn.cursor() as cur:
                # cur.execute("INSERT INTO backend_price (product_id, brand_id, shop_id, price, timestamp) VALUES (%s, %s, %s, %s, %s);", ("rtx3090", "msi", "xkom", "1201", "2023-01-01 00:01"))
                cur.execute(query, params)
                query_type = query.split(' ', 1)[0].lower()
                if query_type in ['select', 'with']:
                    response = cur.fetchall()
                elif query_type in ['insert', 'delete', 'drop', 'create']:
                    conn.commit()
                    response = None
                else:
                    raise Exception(f'Query not implemented')
                # if not silent:
                #     log.debug(f'{query}, {params}')
                #     log.debug(response)
                #     log.debug(f'Rows affected: {cur.rowcount}')
        return DatabaseResposne(response, cur.rowcount)


