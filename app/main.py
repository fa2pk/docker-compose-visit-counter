import os
import psycopg2
from flask import Flask

app = Flask(__name__)

def get_db_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        port=os.environ.get("DB_PORT", "5432"),
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    )

@app.route("/", methods=["GET"])
def root():
    conn = get_db_conn()
    conn.autocommit = True

    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS visits (
                id SERIAL PRIMARY KEY,
                visited_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
            );
        """)
        cur.execute("INSERT INTO visits DEFAULT VALUES;")
        cur.execute("SELECT COUNT(*) FROM visits;")
        count = cur.fetchone()[0]

    conn.close()
    return f"Hello! I have been visited {count} times\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
