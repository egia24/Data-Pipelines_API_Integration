import psycopg2

def get_connect():
    conn = psycopg2.connect(
        host = 'localhost',
        port = 5432,
        database = 'webscraping',
        user = 'postgres',
        password = 'kukang12'
    )
    return conn


get_connect()