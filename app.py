from flask import Flask, render_template, request
import pickle
from model import recommend_movies

app = Flask(__name__)

movies_list = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

@app.route('/')
def index():
    return render_template('index.html', movies=movies_list['title'].tolist())

@app.route('/recommend', methods=['POST'])
def recommend():
    movie = request.form.get('movie')
    recommended_movies = recommend_movies(movie, movies_list, similarity)

    if not recommended_movies:
        return render_template('index.html', movies=movies_list['title'].tolist(), error="Movie not found.")

    return render_template('index.html', movies=movies_list['title'].tolist(), recommended_movies=recommended_movies)

if __name__ == '__main__':
    # a comment here that it should be disabled in production
    app.run(debug=True)
