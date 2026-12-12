from sqlalchemy import text

from app.db import check_connection, engine

print("Connection works:", check_connection())

with engine.connect() as conn:
    row = conn.execute(
        text("SELECT extname, extversion FROM pg_extension WHERE extname = 'vector'")
    ).first()
print("pgvector extension:", row)