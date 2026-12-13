
import streamlit as st

from recommender import get_recommendations
from movie_api import (
    get_malayalam_movies,
    search_malayalam_movie
)


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="FilmShelf | Malayalam Movie Recommender",
    page_icon="🎬",
    layout="wide"
)


# --------------------------------------------------
# 2. CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>

/* Import Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Cormorant+Garamond:ital,wght@1,600&family=Dancing+Script:wght@700&family=Poppins:wght@400;500;600;700&display=swap');


/* --------------------------------
   MAIN BACKGROUND
-------------------------------- */

.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #DCEAF2;
    font-family: 'Poppins', sans-serif;
}


/* --------------------------------
   GENERAL TYPOGRAPHY
-------------------------------- */

.stApp p,
.stApp label,
.stApp li {
    font-family: 'Poppins', sans-serif !important;
    color: #000000 !important;
}


/* --------------------------------
   FILMSHELF LOGO
-------------------------------- */

.filmshelf-title {
    font-family: 'Dancing Script', cursive !important;
    font-size: 85px !important;
    font-weight: 700 !important;
    color: #29465B !important;
    text-align: center;
    margin-top: 10px;
    margin-bottom: 5px;
    line-height: 1.3;
}


/* --------------------------------
   SUBTITLE
-------------------------------- */

.filmshelf-subtitle {
    font-family: 'Poppins', sans-serif !important;
    font-size: 17px;
    font-weight: 600;
    color: #496579 !important;
    text-align: center;
    margin-bottom: 25px;
    letter-spacing: 2px;
    text-transform: uppercase;
}


/* --------------------------------
   INTRODUCTORY SENTENCE
-------------------------------- */

.filmshelf-intro {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 27px;
    font-style: italic;
    font-weight: 600;
    color: #496579 !important;
    text-align: center;
    margin-top: 25px;
    margin-bottom: 30px;
    letter-spacing: 0.5px;
}


/* --------------------------------
   CINEMATIC SECTION HEADINGS
-------------------------------- */

.stApp h2,
.stApp h3 {
    font-family: 'Cinzel', serif !important;
    font-weight: 600 !important;
    color: #29465B !important;
    letter-spacing: 1px;
}


/* --------------------------------
   MOVIE TITLES
-------------------------------- */

.stApp h1 {
    font-family: 'Cinzel', serif !important;
    color: #29465B !important;
    font-weight: 600 !important;
}


/* --------------------------------
   MOVIE CARDS
-------------------------------- */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #B7C9D5;
    border-radius: 14px;
    padding: 15px;
    box-shadow: 0 4px 12px rgba(41, 70, 91, 0.08);
}


/* --------------------------------
   INPUT BOX
-------------------------------- */

.stTextInput input {
    background-color: #FFFFFF;
    color: #000000 !important;
    border: 1px solid #B7C9D5;
    border-radius: 8px;
    font-family: 'Poppins', sans-serif !important;
}

.stTextInput label {
    color: #000000 !important;
    font-weight: 500;
}


/* --------------------------------
   BUTTONS
-------------------------------- */

.stButton button {
    background-color: #29465B;
    color: #FFFFFF !important;
    border-radius: 8px;
    border: none;
    padding: 10px 22px;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 500;
    transition: 0.3s ease;
}

.stButton button:hover {
    background-color: #496F89;
    color: #FFFFFF !important;
    border: none;
}


/* --------------------------------
   DIVIDERS
-------------------------------- */

hr {
    border-color: #B7C9D5;
}


/* --------------------------------
   FOOTER
-------------------------------- */

.stCaption {
    color: #496579 !important;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. LOAD MOVIE CATALOGUE
# --------------------------------------------------

movie_catalogue = get_malayalam_movies(total_pages=25)


# --------------------------------------------------
# 4. APPLICATION HEADER
# --------------------------------------------------

st.markdown(
    '<div class="filmshelf-title">FilmShelf</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="filmshelf-subtitle">'
    'Your Malayalam Movie Recommendation System'
    '</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="filmshelf-intro">'
    'Every movie tells a story. Discover your next favourite.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# 5. MOVIE INPUT
# --------------------------------------------------

st.header("🍿 Find Similar Movies")

movie_name = st.text_input(
    "Enter a Malayalam movie name",
    placeholder="e.g. Ozler, Drishyam, Premam"
)


# --------------------------------------------------
# 6. RECOMMENDATION ENGINE
# --------------------------------------------------

if st.button("Find Similar Movies", type="primary"):

    if not movie_name.strip():

        st.warning("Please enter a movie name.")

    elif not movie_catalogue:

        st.error("Unable to load the movie catalogue.")

    else:

        # Search the existing movie catalogue
        matching_movies = [
            movie for movie in movie_catalogue
            if movie["title"].strip().lower()
            == movie_name.strip().lower()
        ]

        # If the movie is not in the catalogue,
        # search TMDB
        if matching_movies:

            selected_movie = matching_movies[0]

        else:

            with st.spinner("Searching TMDB for your movie..."):

                selected_movie = search_malayalam_movie(
                    movie_name.strip()
                )

        # Check whether the movie was found
        if not selected_movie:

            st.error(
                "Movie not found. Please check the title "
                "or try another Malayalam movie."
            )

        else:

            selected_title = selected_movie["title"]

            # Display the original movie
            st.subheader("🎬 Your Selected Movie")

            with st.container(border=True):

                col1, col2 = st.columns([1, 3])

                with col1:

                    poster_path = selected_movie.get("poster_path")

                    if poster_path:

                        poster_url = (
                            "https://image.tmdb.org/t/p/w500"
                            f"{poster_path}"
                        )

                        st.image(
                            poster_url,
                            use_container_width=True
                        )

                    else:

                        st.write("Poster unavailable")

                with col2:

                    st.title(selected_movie["title"])

                    st.write(
                        "📅 Year:",
                        selected_movie["year"]
                    )

                    st.write(
                        "🎭 Genre:",
                        selected_movie["genre"]
                    )

                    st.write(
                        selected_movie["description"]
                    )

            st.success(
                f"Found your movie: {selected_title}"
            )

            # Add selected movie to catalogue
            # if it is not already present
            existing_ids = {
                movie.get("tmdb_id")
                for movie in movie_catalogue
            }

            if selected_movie.get("tmdb_id") not in existing_ids:

                movie_catalogue.append(selected_movie)

            # Generate recommendations
            recommendations = get_recommendations(
                selected_title,
                movie_catalogue,
                top_n=3
            )

            st.divider()

            st.subheader(
                f"🎥 Movies Similar to {selected_title}"
            )

            if not recommendations.empty:

                cols = st.columns(3)

                for index, (_, movie) in enumerate(
                    recommendations.iterrows()
                ):

                    with cols[index % 3]:

                        with st.container(border=True):

                            # Display movie poster
                            poster_path = movie.get("poster_path")

                            if poster_path:

                                poster_url = (
                                    "https://image.tmdb.org/t/p/w500"
                                    f"{poster_path}"
                                )

                                st.image(
                                    poster_url,
                                    use_container_width=True
                                )

                            else:

                                st.write("🎬 Poster unavailable")

                            # Display movie information
                            st.subheader(movie["title"])

                            st.write(
                                "📅 Year:",
                                movie["year"]
                            )

                            st.write(
                                "🎭 Genre:",
                                movie["genre"]
                            )

                            st.write(
                                movie.get(
                                    "description",
                                    "Description unavailable."
                                )
                            )

            else:

                st.info(
                    "We found the movie, but couldn't "
                    "generate similar recommendations."
                )


# --------------------------------------------------
# 7. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "FilmShelf | Discover the world of Malayalam cinema 🎬"
)
