# Movie Watchlist

A command-line app, written in Python, for keeping track of movies you want to watch. Your list is saved to a file, so it's still there the next time you run the program.

## Features

- Add movies to your watchlist (duplicates are blocked, and titles aren't case-sensitive)
- View your full watchlist
- Mark movies as watched
- Rate movies with a number (invalid ratings are rejected)
- Remove movies
- Saves automatically after every change and loads on startup

## How to run

Requires Python 3.

```
python3 MovieWatchlist.py

```

Your movies are saved in a `watchlist.json` file in the same folder as the script. If the file doesn't exist yet, the program starts with an empty list.

## Example

```
1) View watchlist
2) Add a movie
3) Mark a movie as watched
4) Rate a movie
5) Remove a movie
6) Exit

What would you like to do? 2

What movie do you want to add? The Harder They Fall
...
What would you like to do? 3
What movie have you watched? The Harder They Fall
The Harder They Fall marked as watched.
...
What would you like to do? 4
What movie do you want to rate? The Harder They Fall
What do you rate The Harder They Fall? 8
The Harder They Fall rated 8.0.
...
What would you like to do? 1
Title: The Harder They Fall
Watched: True
Rating: 8.0
...
What would you like to do? 6
See you soon!
```

(The menu reprints between steps, so it's shortened with `...`.)

## How it's built

The program uses two classes:

- **`Movie`** holds one movie's data (title, watched status, rating, recommendation) and knows how to display itself.
- **`Watchlist`** holds the list of movies and handles adding, finding, rating, removing, saving, and loading.

Other details:

- Movies are saved as JSON and rebuilt into `Movie` objects when the file loads.
- A missing save file is handled with `try`/`except`, so the program doesn't crash on first run.
- Title lookups are case-insensitive, so "heat" and "Heat" are the same movie.

## What I learned

This started as a script made of separate functions and a list of dictionaries. I refactored it into classes to cut out repeated code, and make the code cleaner (searching and saving had been copied into several functions). Along the way I practiced object-oriented design, file I/O with JSON, error handling, input validation, and using Git and GitHub.

## Ideas for next steps

- Add menu options for average rating and viewing only watched movies
- Write automated tests with pytest
- Turn it into a web app with Flask and a database
