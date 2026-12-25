import json
import os
class Movie:
    def __init__(self, title):
        self.title = title
        self.watched = False
        self.rating = None
        self.recommend = None

    def display(self):
        print(f"Title: {self.title}")
        print(f"Watched: {self.watched}")
        print(f"Rating: {self.rating}")

class Watchlist:
    def __init__(self):
        self.movies = []
    
    def save_to_file(self, filename):
        data = []
        for movie in self.movies:
            data.append(movie.__dict__)
        with open(filename, 'w') as f:
            json.dump(data, f)

    def add_movie(self, title):
        if self.find(title) is not None:
            print("This movie is already in the watchlist")
            return
        movie = Movie(title)
        self.movies.append(movie)
    
    def view(self):
        if not self.movies:
            print("You have an empty watchlist")
            return
        for movie in self.movies:
            movie.display()
    
    def find (self, title):
        for movie in self.movies:
            if movie.title.lower() == title.lower():
                return movie
        return None
    
    def mark_watched(self, title):
        movie = self.find(title)
        if movie is None:
            print("Movie not in watchlist.")
        else:
            movie.watched = True
            print (f"{title} marked as watched.")
    
    def remove_movie(self, title):
        movie = self.find(title)
        if movie is None:
            print("Movie not found")
        else:
            self.movies.remove(movie)
            print(f"{title} has been removed.")
    
    def rate_movie(self, title, rating):
        movie = self.find(title)
        if movie is None:
            print("Movie not found")
            return
        try:
            movie.rating = float(rating)
        except ValueError:
            print("Invalid rating. Please enter a number.")
            return
        print(f"{title} has been rated {movie.rating}.")
    
    def view_watched(self):
        for movie in self.movies:
            if movie.watched:
                movie.display()

    def average_rating(self):
        all_ratings = []
        for m in self.movies:
            if m.rating is  None:
                continue
                
            all_ratings.append(m.rating)
            
        if not all_ratings:
            print("No ratings available.")
            return
        average = sum(all_ratings) / len(all_ratings)
        print(f"Average rating: {average}")
    
    def load_from_file(self, filename):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
        except FileNotFoundError:
            print("No saved watchlist found.")
            return
            
        for d in data:
            movie = Movie(d['title'])
            movie.watched = d['watched']
            movie.rating = d['rating']
            movie.recommend = d['recommend']
            self.movies.append(movie)
            
        
    


my_list = Watchlist()
my_list.add_movie("Spiderman")
my_list.add_movie("The Batman")
my_list.add_movie("Training Day")
my_list.add_movie("They Cloned Tyrone")
my_list.add_movie("Elf")
my_list.save_to_file("/Users/kyrob/test.json")
my_list.load_from_file("/Users/kyrob/test.json")

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "watchlist.json")

my_list = Watchlist()
my_list.load_from_file(FILENAME)

while True:
    print()
    print("1) View watchlist")
    print("2) Add a movie")
    print("3) Mark a movie as watched")
    print("4) Rate a movie")
    print("5) Remove a movie")
    print("6) Exit")
    choice = input("What would you like to do? ")

    if choice == '1':
        my_list.view()
    elif choice == '2':
        title = input("What movie do you want to add? ")
        my_list.add_movie(title)
        my_list.save_to_file(FILENAME)
    elif choice == '3':
        title = input("What movie have you watched? ")
        my_list.mark_watched(title)
        my_list.save_to_file(FILENAME)
    elif choice == '4':
        title = input("What movie do you want to rate? ")
        rating = input(f"What do you rate {title}? ")
        my_list.rate_movie(title, rating)
        my_list.save_to_file(FILENAME)
    elif choice == '5':
        title = input("What movie do you want to remove? ")
        my_list.remove_movie(title)
        my_list.save_to_file(FILENAME)
    elif choice == '6':
        my_list.save_to_file(FILENAME)
        print("See you soon!")
        break
    else:
        print("Please choose a number from 1 to 6.")