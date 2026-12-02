"""Mock data is generated from the same catalogue used by the CognoDB seeder."""
from database.catalog import build_catalog

MOVIES = build_catalog()
MOVIE_DETAILS = {
    movie["title"]: {
        "actors": [{"name": name} for name in movie["actors"]],
        "directors": [{"name": movie["director"]}],
        "genres": [{"name": name} for name in movie["genres"]],
    }
    for movie in MOVIES
}
ACTOR_RECOMMENDATIONS = {}
GENRE_RECOMMENDATIONS = {}
