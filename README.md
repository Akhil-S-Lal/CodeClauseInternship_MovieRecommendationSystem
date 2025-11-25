# Movie Recommendation System

This project is a movie recommendation system that suggests movies to users based on their preferences.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/your-repository.git
    cd your-repository
    ```

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Download the dataset:**
    Download the dataset from [Kaggle](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) and place the `tmdb_5000_movies.csv` and `tmdb_5000_credits.csv` files in the root of the project.

4.  **Generate the model:**
    ```bash
    python model.py
    ```

## Running the Application

1.  **Start the Flask server:**
    ```bash
    flask run
    ```

2.  **Open your browser and navigate to:**
    ```
    http://127.0.0.1:5000
    ```

## How to Use

1.  Select a movie from the dropdown list.
2.  Click the "Get Recommendations" button.
3.  The top 5 recommended movies will be displayed.

## References
- [Kaggle](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)
- [Python Documentation](https://docs.python.org/3/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [scikit-learn Documentation](https://scikit-learn.org/stable/documentation.html)
