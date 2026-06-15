"""
Movie Recommendation Engine
OOP Design:
  - Movie        : encapsulates a single movie's data
  - MovieCatalog : manages and queries the movie collection
  - MovieRecommender : high-level API used by Flask routes
"""


class Movie:
    """Represents a single movie with all its metadata."""

    def __init__(self, title, genre, mood, rating, year, description, poster_emoji):
        self.title = title
        self.genre = genre
        self.mood = mood          # e.g. "happy", "dark", "thrilling"
        self.rating = rating      # float out of 10
        self.year = year
        self.description = description
        self.poster_emoji = poster_emoji

    def matches(self, genre="", mood="", min_rating=0.0):
        """Return True if this movie satisfies the given filters."""
        genre_ok = (not genre) or (self.genre.lower() == genre.lower())
        mood_ok  = (not mood)  or (self.mood.lower()  == mood.lower())
        rating_ok = self.rating >= min_rating
        return genre_ok and mood_ok and rating_ok

    def to_dict(self):
        return {
            "title":       self.title,
            "genre":       self.genre,
            "mood":        self.mood,
            "rating":      self.rating,
            "year":        self.year,
            "description": self.description,
            "poster_emoji": self.poster_emoji,
        }

    def __repr__(self):
        return f"<Movie {self.title!r} ({self.year})>"


class MovieCatalog:
    """Stores and queries the full collection of Movie objects."""

    def __init__(self):
        self._movies: list[Movie] = []

    def add(self, movie: Movie):
        self._movies.append(movie)

    def all_genres(self) -> list[str]:
        return sorted(set(m.genre for m in self._movies))

    def filter(self, genre="", mood="", min_rating=0.0) -> list[Movie]:
        return [m for m in self._movies if m.matches(genre, mood, min_rating)]

    def search(self, query: str) -> list[Movie]:
        q = query.lower()
        return [
            m for m in self._movies
            if q in m.title.lower() or q in m.description.lower() or q in m.genre.lower()
        ]


class MovieRecommender:
    """High-level recommender that wraps MovieCatalog with business logic."""

    def __init__(self):
        self._catalog = MovieCatalog()
        self._seed_catalog()

    # ------------------------------------------------------------------ #
    #  Public API                                                          #
    # ------------------------------------------------------------------ #

    def get_all_genres(self) -> list[str]:
        return self._catalog.all_genres()

    def recommend(self, genre="", mood="", min_rating=0.0) -> list[dict]:
        movies = self._catalog.filter(genre=genre, mood=mood, min_rating=min_rating)
        movies.sort(key=lambda m: m.rating, reverse=True)
        return [m.to_dict() for m in movies]

    def search(self, query: str) -> list[dict]:
        results = self._catalog.search(query)
        results.sort(key=lambda m: m.rating, reverse=True)
        return [m.to_dict() for m in results]

    # ------------------------------------------------------------------ #
    #  Seed data                                                           #
    # ------------------------------------------------------------------ #

    def _seed_catalog(self):
        movies_data = [
            # Action
            ("The Dark Knight",   "Action", "dark",      9.0, 2008, "Batman faces the Joker in a gripping battle for Gotham's soul.", "🦇"),
            ("Mad Max: Fury Road","Action", "thrilling",  8.1, 2015, "A post-apocalyptic chase through a brutal wasteland.", "🚗"),
            ("John Wick",         "Action", "thrilling",  7.4, 2014, "An ex-hitman hunts down those who wronged him.", "🔫"),
            ("Top Gun: Maverick", "Action", "happy",      8.3, 2022, "Maverick pushes the limits as a top naval aviator.", "✈️"),
            # Comedy
            ("The Grand Budapest Hotel","Comedy","happy", 8.1, 2014, "A whimsical adventure through a legendary European hotel.", "🏨"),
            ("Superbad",          "Comedy", "happy",      7.6, 2007, "Two best friends try to survive their last high-school party.", "🎉"),
            ("Knives Out",        "Comedy", "thrilling",  7.9, 2019, "A sharp whodunit with surprising twists.", "🔪"),
            # Drama
            ("The Shawshank Redemption","Drama","dark",  9.3, 1994, "Two imprisoned men find hope and friendship.", "🏛️"),
            ("Parasite",          "Drama",  "dark",       8.5, 2019, "Class tensions explode in a Seoul household.", "🏠"),
            ("Forrest Gump",      "Drama",  "happy",      8.8, 1994, "A kind-hearted man witnesses decades of American history.", "🍫"),
            ("A Beautiful Mind",  "Drama",  "thrilling",  8.2, 2001, "A genius mathematician battles schizophrenia.", "🧠"),
            # Sci-Fi
            ("Inception",         "Sci-Fi", "thrilling",  8.8, 2010, "A thief who steals secrets through dream-sharing technology.", "🌀"),
            ("Interstellar",      "Sci-Fi", "dark",       8.6, 2014, "Astronauts travel beyond the galaxy to save humanity.", "🚀"),
            ("The Matrix",        "Sci-Fi", "thrilling",  8.7, 1999, "A hacker discovers reality is a simulated world.", "💊"),
            ("Arrival",           "Sci-Fi", "dark",       7.9, 2016, "A linguist works to communicate with alien visitors.", "🛸"),
            # Horror
            ("Get Out",           "Horror", "thrilling",  7.7, 2017, "A Black man uncovers a disturbing secret at his girlfriend's family estate.", "😱"),
            ("Hereditary",        "Horror", "dark",       7.3, 2018, "A family unravels sinister secrets after their matriarch's death.", "👁️"),
            ("A Quiet Place",     "Horror", "thrilling",  7.5, 2018, "A family struggles to survive creatures that hunt by sound.", "🤫"),
            # Romance
            ("La La Land",        "Romance","happy",      8.0, 2016, "A pianist and actress chase their dreams in Los Angeles.", "🎵"),
            ("Pride & Prejudice", "Romance","happy",      7.8, 2005, "Elizabeth Bennet navigates love and social class in Regency England.", "💌"),
            ("Eternal Sunshine",  "Romance","dark",       8.3, 2004, "A couple erases each other from their memories after a breakup.", "🧹"),
            # Animation
            ("Spider-Man: ITSV",  "Animation","thrilling",8.4, 2018, "Miles Morales becomes Spider-Man in a multi-verse adventure.", "🕷️"),
            ("Spirited Away",     "Animation","happy",    8.6, 2001, "A girl navigates a mysterious spirit world to save her parents.", "🌸"),
            ("WALL-E",            "Animation","happy",    8.4, 2008, "A lonely robot finds love amid Earth's ruins.", "🤖"),
        ]

        for title, genre, mood, rating, year, desc, emoji in movies_data:
            self._catalog.add(Movie(title, genre, mood, rating, year, desc, emoji))
