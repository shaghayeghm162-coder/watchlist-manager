import json
from models import Movie

class WatchListManager:
    def __init__(self):
        self.watchlist = []
    
    def show_movies(self):
        result = "==========Watch List===========\n\n"
        if self.watchlist:
            for index,movie  in enumerate(self.watchlist, start=1):
                result+= f"{index} :\n{movie}\n" 
        else:
            result += "No movie found."
        return result

    def add_movie(self, movie):
        self.watchlist.append(movie)

    def mark_as_watched(self, title):
        for movie in self.watchlist:
            if movie.title == title:
                movie.status = "watched"            
                return
        return "No movie found."

    def rate_movie(self, title, rating):
        for movie in self.watchlist:
            if movie.title == title:
                if movie.status.lower()== "watched":
                    movie.rating = rating
                    return                   
                else:
                    return "First watch movie then rating!"
        else:
            return "No movie found."
            
    def search_movie(self, keyword):
        search = []
        for movie in self.watchlist:
            if keyword.lower() in movie.title.lower() or keyword.lower() in movie.director.lower():
                search.append(movie) 
        if search:
            return search
        else:
            return "No movie found."
            
    def delete_movie(self, title):
        for movie in self.watchlist:
            if movie.title.lower() == title.lower() :
                self.watchlist.remove(movie)
                break

    def show_statistics(self):
        total_movies = len(self.watchlist)
        watched = 0
        unwatched = 0 
        sum_rating = 0
        rated_movies = 0
        for movie in self.watchlist:
            if movie.status.lower() == "watched":
                watched += 1
            else:
                unwatched += 1
        for movie in self.watchlist:
            if movie.rating is not None:
                sum_rating += movie.rating
                rated_movies +=1
        if rated_movies > 0:
            average = sum_rating/ rated_movies
        else:
            average = 0

        return f"Total movies : {total_movies}\nWatched : {watched}\nUnwatched : {unwatched}\nAvarage rating: {average} "

    def save_to_file(self):
        with open("movies.json", "w") as f:
            json.dump([movie.to_dict() for movie in self.watchlist], f)

    def load_from_file(self):
        try:
            with open("movies.json", "r") as f:
                data = json.load(f)
                self.watchlist = [Movie.from_dict(item) for item in data]
        except FileNotFoundError:
            self.watchlist

    def filter_by_genre(self, genre):
        result = []
        for movie in self.watchlist:
            if movie.genre.lower() == genre.lower():
                result.append(movie)
        return result

    def __str__(self):
        return self.show_movies()
