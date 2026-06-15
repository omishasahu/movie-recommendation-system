# 🎬 CineMatch — Movie Recommendation System

A Flask web app with a clean OOP Python backend and a dark-themed UI.

## Project Structure

```
movie_recommender/
├── app.py            ← Flask routes
├── movie_engine.py   ← OOP engine (Movie, MovieCatalog, MovieRecommender)
├── templates/
│   └── index.html    ← UI (HTML + CSS combined)
├── requirements.txt
└── README.md
```

## OOP Design

| Class | Responsibility |
|---|---|
| `Movie` | Encapsulates a single movie's data + `matches()` / `to_dict()` |
| `MovieCatalog` | Stores all movies, provides `filter()` and `search()` |
| `MovieRecommender` | High-level API used by Flask; seeds the catalog |

## Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the server
python app.py

# 3. Open browser
http://127.0.0.1:5000
```

## Features
- Filter by **Genre**, **Mood**, and **Minimum Rating**
- **Search** movies by title, keyword, or genre
- Fully sorted results by rating (highest first)
- Responsive dark UI — no external CSS libraries needed
