from MovieWatchlist import Watchlist

def test_add_movie():
    w = Watchlist()
    w.add_movie("Heat")
    assert len(w.movies) == 1

def test_no_duplicates():
    w = Watchlist()
    w.add_movie("Heat")
    w.add_movie("heat")
    assert len(w.movies) == 1

def test_mark_watched():
    w = Watchlist()
    w.add_movie("Black Panther")
    w.mark_watched("Black Panther")
    assert w.find("Black Panther").watched == True

def test_rate_invalid():
    w = Watchlist()
    w.add_movie("Black Panther")
    w.rate_movie("Black Panther", "great")
    assert w.find("Black Panther").rating is None