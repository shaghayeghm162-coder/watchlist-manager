from models import Movie
from manager import WatchListManager


    
manager = WatchListManager()
manager.load_from_file()

while True:
    print("=============Menu=============\n\n")
    print("1.Show movies\n2.Add movie\n3.Rate movie\n4.Search movie\n5.Delete movie\n6.Show statistics\n7.Mark as watchwd\n8.filter by genre\n9.exit")
    print("==============================\n\n")
    choise = input("Enter number(1-9): ")

    if choise == "9":
        print("GOOD BYE.")
        break
    elif choise == "1" :
        print(manager.show_movies())
    elif choise == "2":
        tltle = input("Enter title: \n")
        director = input("Enter director: \n")
        gener = input("Entar gener: \n")
        movie = Movie(tltle, director, gener)
        manager.add_movie(movie)
        manager.save_to_file()
        print("Done!")
    elif choise == "3":
        title = input("Enter title: ")
        rate = float(input("Enter rate: "))
        result = manager.rate_movie(title, rate)
        manager.save_to_file()
        if result:
            print(result)
    elif choise == "4":
        keyword = input("Enter keyword: ")
        result = manager.search_movie(keyword)
        if isinstance(result, list):
            for movie in result:
                print(movie)
        else:
            print(result)
    elif choise == "5":
        title = input("Enter title: ")
        manager.delete_movie(title)
        manager.save_to_file()
        print("Movie deleted.")
    elif choise == "6":
        print(manager.show_statistics())
    elif choise == "7":
        title = input("Enter title that you watched: ")
        manager.mark_as_watched(title)
        manager.save_to_file()
        print("done!")
    elif choise == "8":
        genre = input("Enter genre: \n")
        result = manager.filter_by_genre(genre)
        if  result:
           for movie in result:
               print(movie)
        else:
           print("No movie found in this genre.")

    else:
        print("Invalue number!!\nPlease enter right number.\n")