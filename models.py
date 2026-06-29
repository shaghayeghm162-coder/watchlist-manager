class Movie:
    def __init__(self, title, director, genre, status="unwatched", rating=None):
        self.title = title
        self.director = director
        self.genre = genre
        self.status = status
        self.rating = rating
    
    def to_dict(self):
        return{
            "title": self.title,
            "director": self.director,
            "genre": self.genre,
            "status": self.status,
            "rating": self.rating
        }
    @staticmethod
    def from_dict(data):
        return Movie(
            data["title"],
            data["director"],
            data["genre"],
            data["status"],
            data["rating"]
        )
    
    def __str__(self):
        return f"Title: {self.title}\nDirector: {self.director}\nGener: {self.genre}\nStatus: {self.status}\nRating: {self.rating}\n"