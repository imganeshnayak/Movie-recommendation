# 🎬 Movie Recommender System

A beautiful, modern web application built with Django that recommends movies based on your search. It features a professional, responsive UI and displays movie posters in a gallery grid format for an engaging user experience.

![Screenshot](screenshot.png)

## Features

- 🔍 **Search by Movie Title**: Enter any movie title to get smart recommendations.
- 🖼️ **Poster Gallery**: Recommendations are shown as large, attractive cards with movie posters.
- 💡 **Modern UI**: Responsive, dark-themed design with a clean layout and smooth grid.
- ⚡ **Fast & Accurate**: Uses pre-trained models and similarity data for instant results.

## How It Works

1. **User Input**: Enter a movie title in the search bar.
2. **Recommendation Engine**: The backend loads a trained similarity model and movie metadata to find the most similar movies.
3. **Poster Integration**: Each recommended movie is displayed with its poster (from `posters.json`).
4. **Grid Display**: Results are shown in a visually appealing grid of cards.

## Setup Instructions

1. **Clone the Repository**
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```
2. **Install Dependencies**
   - Make sure you have Python 3.8+ and pip installed.
   - Install Django and required packages:
     ```bash
     pip install django scikit-learn pandas
     ```
3. **Add Model Files**
   - Place your `movie_list.pkl`, `similarity.pkl`, and `posters.json` in the correct folders as shown below.

   ```
   project/
   ├── manage.py
   ├── movierec/
   │   └── posters.json
   ├── model_files/
   │   ├── movie_list.pkl
   │   └── similarity.pkl
   └── movies/
       └── ...
   ```

4. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

5. **Start the Server**
   ```bash
   python manage.py runserver
   ```
   Visit [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## Customization
- To change the look, edit `movies/templates/movies/recommender.html`.
- To improve recommendations, update your model files or logic in `movies/recommender_engine.py`.

## Screenshots
Add a screenshot of your running app here for best effect!

---

**Made with ❤️ using Django and Bootstrap.**
