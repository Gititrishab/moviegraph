"""Idempotent, non-destructive CognoDB seed command. Run: python -m database.seed"""
from database.connection import driver
from database.catalog import build_catalog

CONSTRAINTS = [
    "CREATE CONSTRAINT movie_title IF NOT EXISTS FOR (m:Movie) REQUIRE m.title IS UNIQUE",
    "CREATE CONSTRAINT actor_name IF NOT EXISTS FOR (a:Actor) REQUIRE a.name IS UNIQUE",
    "CREATE CONSTRAINT director_name IF NOT EXISTS FOR (d:Director) REQUIRE d.name IS UNIQUE",
    "CREATE CONSTRAINT genre_name IF NOT EXISTS FOR (g:Genre) REQUIRE g.name IS UNIQUE",
]
UPSERT = """
MERGE (m:Movie {title:$title})
SET m.release_year=$release_year, m.rating=$rating,
    m.description=$description, m.poster_url=$poster_url
WITH m
MERGE (d:Director {name:$director})
MERGE (d)-[:DIRECTED]->(m)
WITH m
UNWIND $actors AS actor_name
MERGE (a:Actor {name:actor_name})
MERGE (a)-[:ACTED_IN]->(m)
WITH DISTINCT m
UNWIND $genres AS genre_name
MERGE (g:Genre {name:genre_name})
MERGE (m)-[:HAS_GENRE]->(g)
RETURN count(DISTINCT m) AS processed
"""

def seed_database():
    if driver is None:
        raise RuntimeError("CognoDB is disabled. Configure credentials and set MOCK_MODE=false.")
    with driver.session() as session:
        for statement in CONSTRAINTS:
            session.run(statement).consume()
        for movie in build_catalog():
            session.run(UPSERT, **movie).consume()
        total = session.run("MATCH (m:Movie) RETURN count(m) AS total").single()["total"]
    print(f"Seed complete. Catalogue processed: {len(build_catalog())}; Movie nodes in database: {total}.")
    print("No existing nodes were deleted; rerunning this seed is safe.")

if __name__ == "__main__":
    try:
        seed_database()
    finally:
        if driver:
            driver.close()
