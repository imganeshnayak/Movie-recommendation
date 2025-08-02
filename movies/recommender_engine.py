import pickle
import os
import json

MODEL_DIR = os.path.dirname(__file__)
POSTER_PATH = os.path.join(MODEL_DIR, '../movierec/posters.json')

# Load movie list DataFrame
with open(os.path.join(MODEL_DIR, '../model_files/movie_list.pkl'), 'rb') as f:
    movie_list = pickle.load(f)

# Load similarity matrix
with open(os.path.join(MODEL_DIR, '../model_files/similarity.pkl'), 'rb') as f:
    similarity = pickle.load(f)

# Load posters
with open(POSTER_PATH, 'r', encoding='utf-8') as f:
    posters = json.load(f)

def recommend_movies(title, top_n=5):
    title = title.lower()
    print(f"[DEBUG] Searching for title: {title}")
    print(f"[DEBUG] Total movies in list: {len(movie_list)}")
    print(f"[DEBUG] First 5 movies: {movie_list.head(5)}")
    # Find the index of the movie by title column
    if 'title' not in movie_list.columns:
        print("[DEBUG] No 'title' column found in movie_list DataFrame.")
        return ["No 'title' column in movie list."]
    matches = movie_list[movie_list['title'].str.lower().str.contains(title, na=False)]
    print(f"[DEBUG] Matching movies: {matches[['title']].head(5)}")
    if matches.empty:
        print("[DEBUG] No matching movie found.")
        return ["No matching movie found."]
    idx = matches.index[0]
    # Get similarity scores
    sim_scores = list(enumerate(similarity[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    recommended = []
    for i, score in sim_scores[1:top_n+1]:
        movie_title = movie_list.iloc[i]['title']
        poster_url = posters.get(movie_title, None)
        recommended.append({'title': movie_title, 'poster': poster_url})
    print(f"[DEBUG] Recommendations: {recommended}")
    return recommended
