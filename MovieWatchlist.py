import json

try:
    with open('watchlist.json', 'r') as file:
        movie_info = json.load(file)
except FileNotFoundError:
    movie_info = []

def add_movie():
    movie = input("What movie are you adding? ").title()
    if not movie or len(movie) < 2:
        print("Please type in a valid movie")
        print()
        return
    else:
        for m in movie_info:
            if m["Title"] == movie:
                print("This movie is already in the watchlist.")
                return
        else:
            movie_info.append({
                "Title": movie,
                "Watched": False,
                "Rating": None,
                "Recommend": None
            })
            print(f"{movie} has been added to the watchlist")
            with open('watchlist.json', 'w') as file:
                json.dump(movie_info, file)

def remove_movie():
    removal = input("What movie do you want to take out? ").title()
    for m in movie_info:
        if m["Title"] == removal:
            movie_info.remove(m)
            print(f"{removal} has been removed.")
            with open('watchlist.json', 'w') as file:
                json.dump(movie_info, file)
            return
    print("Movie not found in watchlist.")

def mark_as_watched():
    marked = input("What movie did you watch? ").title()
    for m in movie_info:
        if m["Title"] == marked:
            if m["Watched"] == False:
                m["Watched"] = True
                print("Movie marked as watched.")
                with open('watchlist.json', 'w') as file:
                    json.dump(movie_info, file)
                return
            else:
                print("Movie already marked as 'watched'")
                return
    print("Movie not found.")

def view_watchlist():
    if not movie_info:
        print("You have an empty watchlist.")
        return
    for m in movie_info:
        if m["Rating"] == None:
            rating_status = "Not rated yet"
        else:
            rating_status = m["Rating"]
        watched_status = 'Yes' if m["Watched"] else "No"
        recommend_status = 'Yes' if m["Recommend"] else "No"
        print()
        print(f"Title: {m['Title']}")
        print()
        print(f"Watched: {watched_status}")
        print()
        print(f"Rating: {rating_status}")
        print()
        print(f"Would you watch again? {recommend_status}")
        print()

def add_rating():
    movie = input("What movie do you want to rate? ").title()
    for m in movie_info:
        if m["Title"] == movie:
            if m["Rating"] is not None:
                print(f"This movie was already rated at {m['Rating']}.")
                updt = input("Do you want to update the rating? (yes/no) ").lower()
                if updt == 'no':
                    return
            rates = input("What do you rate it? ")
            if rates.isalpha():
                print("Give a number rating please.")
                return
            m["Rating"] = rates
            again = input("Would you watch this again? (yes/no) ").lower()
            if again == 'yes':
                m["Recommend"] = True
            else:
                m["Recommend"] = False
            print("Rating saved!")
            with open('watchlist.json', 'w') as file:
                json.dump(movie_info, file)
            return
    print("Movie not found.")

while True:
    print("Welcome to your movie watchlist!")
    print("Here are your choices for your watchlist:")
    print()
    print('1) Add a movie')
    print('2) Remove a movie')
    print('3) View your watchlist')
    print('4) Add/Update a rating')
    print('5) Mark a movie as watched')
    print('6) Exit')
    print()
    choice = input("What do you want to do? ")
    if choice == '1':
        add_movie()
    elif choice == '2':
        remove_movie()
    elif choice == '3':
        view_watchlist()
    elif choice == '4':
        add_rating()
    elif choice == '5':
        mark_as_watched()
    elif choice == '6':
        print("See you later!")
        break