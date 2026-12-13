import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def get_recommendations(movie_title, movie_catalogue, top_n=3):

    # Convert movie catalogue into a DataFrame
    movies_df = pd.DataFrame(movie_catalogue)

    # Combine genre and description
    movies_df["features"] = (
        movies_df["genre"] + " " + movies_df["description"]
    )

    # Convert text into numerical vectors
    tfidf = TfidfVectorizer(stop_words="english")

    tfidf_matrix = tfidf.fit_transform(movies_df["features"])

    # Calculate similarity between movies
    similarity_matrix = cosine_similarity(tfidf_matrix)

    # Find the selected movie's position
    movie_index = movies_df[
        movies_df["title"].str.lower() == movie_title.lower()
    ].index

    if len(movie_index) == 0:
        return pd.DataFrame()

    movie_index = movie_index[0]

    # Calculate similarity scores
    similarity_scores = list(enumerate(similarity_matrix[movie_index]))

    # Sort movies by similarity
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Exclude the selected movie
    similar_movies = [
        index for index, score in similarity_scores
        if index != movie_index
    ]

    # Return the top recommendations
    recommended_movies = movies_df.iloc[similar_movies[:top_n]]

    return recommended_movies[
        [
            "title",
            "year",
            "genre",
            "description",
            "poster_path",
            "tmdb_id"
        ]
    ]
