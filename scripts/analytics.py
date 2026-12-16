import sqlite3

from assistant.config import DB_PATH

db = sqlite3.connect(DB_PATH)

def show(title, sql):
    print(f"\n{title}")
    for row in db.execute(sql):
        print("  ", row)
        
show(
    "Requests per route, with average response time (ms):",
    """
    SELECT route, COUNT(*) AS requests, ROUND(AVG(response_ms)) AS avg_ms
    FROM request_log
    GROUP BY route
    ORDER BY requests DESC
    """,
)

show(
    "Five slowest requests:",
    """
    SELECT message, route, response_ms
    FROM request_log
    ORDER BY response_ms DESC
    LIMIT 5
    """,
)

show(
    "Messages the assistant could not help with (fallback):",
    """
    SELECT message
    FROM request_log
    WHERE route = 'fallback'
    """,
)

show(
    "Quoted value per products:",
    """
    SELECT p.name, SUM(q.qty) AS units, SUM(q.total) AS value
    FROM quotes q
    JOIN products p ON p.sku = q.sku
    GROUP BY p.sku, p.name
    ORDER BY value DESC
    """,
)