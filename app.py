import os
import psycopg2
import redis
from flask import Flask

app = Flask(__name__)
cache = redis.Redis(host="cache")

@app.route("/")
def home():
    count = cache.incr("hits")
    conn = psycopg2.connect(host="db", dbname="postgres", user="postgres",
                            password=os.environ["DB_PASSWORD"])
    with conn, conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS visits (at TIMESTAMP DEFAULT now())")
        cur.execute("INSERT INTO visits DEFAULT VALUES")
        cur.execute("SELECT count(*) FROM visits")
        total = cur.fetchone()[0]
    conn.close()
    return f"Total visits: {count}, Database count: {total}"

