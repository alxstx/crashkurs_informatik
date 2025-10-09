boxes = {
    "books": ["Faust", "Leben des Galilei", "Die Räuber"],
    "clothes": ["Hemd", "Hosen", "T-Shirt"],
    "food": ["Pizza", "Ramen", "Döner"]
}
# besseres Box, Dictionary von Listen

faust = {
    "author": "Goethe",
    "full_title": "Faust. Der Tragödie Erster Teil",
    "release_year": 1808
}

galilei = {
    "author": "Bertolt Brecht",
    "full_title": "Leben des Galilei",
    "release_year": 1939
}

rauber = {
    "author": "Friedrich Schiller",
    "full_title": "Die Räuber",
    "release_year": 1781
}

books = [faust, galilei, rauber]
# Liste von Dictionaries

boxes["books"] = books
# Ein Dictionary of Lists (mit einer Liste von Dictionaries)


# Letztendlich haben wir also:
boxes = {
    "books": [
        {
            "author": "Goethe",
            "full_title": "Faust. Der Tragödie Erster Teil",
            "release_year": 1808
        },
        {
            "author": "Bertolt Brecht",
            "full_title": "Leben des Galilei",
            "release_year": 1939
        },
        {
            "author": "Friedrich Schiller",
            "full_title": "Die Räuber",
            "release_year": 1781
        }
    ],
    "clothes": ["Hemd", "Hosen", "T-Shirt"],
    "food": ["Pizza", "Ramen", "Döner"]
}

