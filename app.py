# https://docs.streamlit.io/develop/api-reference
import streamlit as st
import pickle
import pandas as pd

def recommend(movie):
    # Find the index of the movie in the DataFrame
    movie_index = movies[movies["title"] == movie].index[0]
    
    # Retrieve the similarity scores for that movie with all other movies
    distances = similarity[movie_index]
    
    # Sort the movies based on similarity score in descending order
    # Skip the first one since it's the movie itself
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    recommneded_movies = []

    # Print the indices of the top 5 most similar movies
    for i in movie_list:
        # fetch poster from api using movie id
        movie_id = i[0]
        recommneded_movies.append(movies.iloc[i[0]].title)
        # print(i[0])
    return recommneded_movies

movies_dict = pickle.load(open("movies_dict.pkl","rb"))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open("similarity.pkl","rb"))

st.title("Movie Recommender System")

selected_movie_name = st.selectbox(
    "Which movie would you like to watch?",
    movies["title"].values
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie_name)
    for i in recommendations:
        st.write(i)