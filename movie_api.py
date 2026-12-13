
import requests
import streamlit as st


TMDB_API_KEY = st.secrets["TMDB_API_KEY"]

GENRE_MAP = {
    28: "Action",
    12: "Adventure",
    16: "Animation",
    35: "Comedy",
    80: "Crime",
    99: "Documentary",
    18: "Drama",
    10751: "Family",
    14: "Fantasy",
    36: "History",
    27: "Horror",
    10402: "Music",
    9648: "Mystery",
    10749: "Romance",
    878: "Science Fiction",
    10770: "TV Movie",
    53: "Thriller",
    10752: "War",
    37: "Western"
}

@st.cache_data(ttl=3600)
def get_malayalam_movies(total_pages=25):

    movies = []

    url = "https://api.themoviedb.org/3/discover/movie"

    for page in range(1, total_pages + 1):

        params = {
            "api_key": TMDB_API_KEY,
            "with_original_language": "ml",
            "with_origin_country": "IN",
            "sort_by": "popularity.desc",
            "include_adult": False,
            "page": page
        }

        try:
            response = requests.get(
                url,
                params=params,
                timeout=20
            )

            response.raise_for_status()

            data = response.json()

            for movie in data.get("results", []):

                movies.append({
                    "title": movie.get("title", ""),
                    "year": movie.get("release_date", "")[:4],
                    "genre": ", ".join(
    GENRE_MAP.get(genre_id, "Other")
    for genre_id in movie.get("genre_ids", [])
),
                    "description": movie.get("overview", ""),
                    "poster_path": movie.get("poster_path"),
                    "tmdb_id": movie.get("id")
                })

        except requests.exceptions.RequestException as error:
            print(f"Error fetching page {page}: {error}")
            continue

    return movies


def search_malayalam_movie(movie_name):

    url = "https://api.themoviedb.org/3/search/movie"

    params = {
        "api_key": TMDB_API_KEY,
        "query": movie_name,
        "language": "en-US",
        "include_adult": False
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        # Keep only Malayalam movies
        results = [
            movie for movie in data.get("results", [])
            if movie.get("original_language") == "ml"
        ]

        if not results:
            return None

        # Select the first Malayalam search result
        movie = results[0]

        return {
            "title": movie.get("title", ""),
            "year": movie.get("release_date", "")[:4],
            "genre": ", ".join(
                GENRE_MAP.get(genre_id, "Other")
                for genre_id in movie.get("genre_ids", [])
            ),
            "description": movie.get("overview", ""),
            "poster_path": movie.get("poster_path"),
            "tmdb_id": movie.get("id")
        }

    except requests.exceptions.RequestException as error:

        print(f"TMDB search error: {error}")

        return None
