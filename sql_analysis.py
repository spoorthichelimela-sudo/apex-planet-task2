import sqlite3
import pandas as pd

df = pd.read_csv("cleaned_ipl_dataset.csv")

conn = sqlite3.connect("ipl.db")

df.to_sql("matches", conn, if_exists="replace", index=False)

query = """
SELECT winner, COUNT(*) AS wins
FROM matches
GROUP BY winner
ORDER BY wins DESC
LIMIT 10;
"""

result = pd.read_sql_query(query, conn)

print(result)

conn.close()