"""Curated MovieGraph catalogue. Poster URLs use the public TMDB image CDN; no API key is used."""
MOVIES = [
# title, year, rating, director, genres, cast, poster path
("Inception",2010,8.8,"Christopher Nolan",["Sci-Fi","Thriller"],["Leonardo DiCaprio","Joseph Gordon-Levitt","Tom Hardy"],"oYuLEt3zVCKq57qu2F8dT7NIa6f.jpg"),
("Interstellar",2014,8.7,"Christopher Nolan",["Sci-Fi","Drama"],["Matthew McConaughey","Anne Hathaway","Jessica Chastain"],"gEU2QniE6E77NI6lCU6MxlNBvIx.jpg"),
("The Dark Knight",2008,9.0,"Christopher Nolan",["Action","Crime"],["Christian Bale","Heath Ledger","Gary Oldman"],"qJ2tW6WMUDux911r6m7haRef0WH.jpg"),
("The Prestige",2006,8.5,"Christopher Nolan",["Drama","Mystery"],["Christian Bale","Hugh Jackman","Scarlett Johansson"],"tRNlZbgNCNOpLpbPEz5L8G8A0JN.jpg"),
("The Matrix",1999,8.7,"Lana Wachowski",["Sci-Fi","Action"],["Keanu Reeves","Laurence Fishburne","Carrie-Anne Moss"],"f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg"),
("Avatar",2009,7.9,"James Cameron",["Sci-Fi","Adventure"],["Sam Worthington","Zoe Saldaña","Sigourney Weaver"],"kyeqWdyUXW608qlYkAgJtqA3t4Y.jpg"),
("Gladiator",2000,8.5,"Ridley Scott",["Action","Drama"],["Russell Crowe","Joaquin Phoenix","Connie Nielsen"],"ty8TGRuvJLPUmAR1H1nRIsgwvim.jpg"),
("The Revenant",2015,8.0,"Alejandro G. Iñárritu",["Adventure","Drama"],["Leonardo DiCaprio","Tom Hardy","Domhnall Gleeson"],"ji3ecJphATlVgWNY0B0RVXZizdf.jpg"),
("Titanic",1997,7.9,"James Cameron",["Drama","Romance"],["Leonardo DiCaprio","Kate Winslet","Billy Zane"],"9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg"),
("Forrest Gump",1994,8.8,"Robert Zemeckis",["Drama","Romance"],["Tom Hanks","Robin Wright","Gary Sinise"],"arw2vcBveWOVZr6pxd9XTd1TdQa.jpg"),
("Pulp Fiction",1994,8.9,"Quentin Tarantino",["Crime","Drama"],["John Travolta","Samuel L. Jackson","Uma Thurman"],"d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg"),
("The Shawshank Redemption",1994,9.3,"Frank Darabont",["Drama"],["Tim Robbins","Morgan Freeman","Bob Gunton"],"q6y0Go1tsGEsmtFryDOJo3dEmqu.jpg"),
("The Godfather",1972,9.2,"Francis Ford Coppola",["Crime","Drama"],["Marlon Brando","Al Pacino","James Caan"],"3bhkrj58Vtu7enYsRolD1fZdja1.jpg"),
("Parasite",2019,8.5,"Bong Joon-ho",["Drama","Thriller"],["Song Kang-ho","Lee Sun-kyun","Cho Yeo-jeong"],"7IiTTgloJzvGI1TAYymCfbfl3vT.jpg"),
("The Departed",2006,8.5,"Martin Scorsese",["Crime","Thriller"],["Leonardo DiCaprio","Matt Damon","Jack Nicholson"],"nT97ifbaV1bZp7y5k2Xb8gW9f4a.jpg"),
("Fight Club",1999,8.8,"David Fincher",["Drama","Thriller"],["Brad Pitt","Edward Norton","Helena Bonham Carter"],"pB8BM7pdSp6B6Ih7QZ4DrQ3PmJK.jpg"),
("Se7en",1995,8.6,"David Fincher",["Crime","Thriller"],["Brad Pitt","Morgan Freeman","Gwyneth Paltrow"],"6yoghtyTpznpBik8EngEmJskVUO.jpg"),
("The Social Network",2010,7.8,"David Fincher",["Drama"],["Jesse Eisenberg","Andrew Garfield","Justin Timberlake"],"n0yj1U0f6t5d8n8z5p6s7a8b9c0.jpg"),
("Whiplash",2014,8.5,"Damien Chazelle",["Drama","Music"],["Miles Teller","J.K. Simmons","Paul Reiser"],"7fn624j5lj3xTme2SgiLCe8k9Mn.jpg"),
("La La Land",2016,8.0,"Damien Chazelle",["Drama","Romance","Music"],["Ryan Gosling","Emma Stone","John Legend"],"uDO8zWDhfWwoFdKS4fzkUJt0rf0.jpg"),
("The Wolf of Wall Street",2013,8.2,"Martin Scorsese",["Biography","Crime"],["Leonardo DiCaprio","Jonah Hill","Margot Robbie"],"34m2tygAYBGqA9MXKhRDtzYd4MR.jpg"),
("Django Unchained",2012,8.5,"Quentin Tarantino",["Western","Drama"],["Jamie Foxx","Christoph Waltz","Leonardo DiCaprio"],"7oE5W6jVZ2x6b4w8q5Q8x5t5w.jpg"),
("Inglourious Basterds",2009,8.4,"Quentin Tarantino",["War","Drama"],["Brad Pitt","Christoph Waltz","Mélanie Laurent"],"7sfbEnaARXDDhKm0CZ7D7uc2sbo.jpg"),
("The Grand Budapest Hotel",2014,8.1,"Wes Anderson",["Comedy","Adventure"],["Ralph Fiennes","Tony Revolori","Saoirse Ronan"],"eWdyYQreja6JGCzqHwJgXW7w1b.jpg"),
("The Truman Show",1998,8.2,"Peter Weir",["Drama","Sci-Fi"],["Jim Carrey","Laura Linney","Ed Harris"],"vuza0WqY239ydxI8acJO3e6L9.jpg"),
("Eternal Sunshine of the Spotless Mind",2004,8.3,"Michel Gondry",["Romance","Sci-Fi"],["Jim Carrey","Kate Winslet","Kirsten Dunst"],"5MwkWH9tYHv3mV9OdYTMR5qreIz.jpg"),
("Blade Runner 2049",2017,8.0,"Denis Villeneuve",["Sci-Fi","Drama"],["Ryan Gosling","Harrison Ford","Ana de Armas"],"gajva2L0rPYkEWjzgFlBXCAVBE5.jpg"),
("Arrival",2016,7.9,"Denis Villeneuve",["Sci-Fi","Drama"],["Amy Adams","Jeremy Renner","Forest Whitaker"],"x2FJsf1El rakyat.jpg"),
("Dune",2021,8.0,"Denis Villeneuve",["Sci-Fi","Adventure"],["Timothée Chalamet","Rebecca Ferguson","Oscar Isaac"],"d5NXSklXo0qyIYkgV94XAgMIckC.jpg"),
("Mad Max: Fury Road",2015,8.1,"George Miller",["Action","Adventure"],["Tom Hardy","Charlize Theron","Nicholas Hoult"],"8tZYtuWe weren.jpg"),
("The Lord of the Rings: The Fellowship of the Ring",2001,8.9,"Peter Jackson",["Fantasy","Adventure"],["Elijah Wood","Ian McKellen","Viggo Mortensen"],"6oom5QYQ2yQTMJIbnvbkBL9cHo6.jpg"),
("The Lord of the Rings: The Two Towers",2002,8.8,"Peter Jackson",["Fantasy","Adventure"],["Elijah Wood","Ian McKellen","Viggo Mortensen"],"5VTN0pR8gcqV3EPUHHfMGnJYN9L.jpg"),
("The Lord of the Rings: The Return of the King",2003,9.0,"Peter Jackson",["Fantasy","Adventure"],["Elijah Wood","Ian McKellen","Viggo Mortensen"],"rCzpDGLbOoPwLjy3OAm5NUPOTrC.jpg"),
("Harry Potter and the Philosopher's Stone",2001,7.6,"Chris Columbus",["Fantasy","Adventure"],["Daniel Radcliffe","Rupert Grint","Emma Watson"],"wuMc08IPKEatf9rnMNXvIDxqP4W.jpg"),
("Harry Potter and the Prisoner of Azkaban",2004,7.9,"Alfonso Cuarón",["Fantasy","Adventure"],["Daniel Radcliffe","Emma Watson","Gary Oldman"],"aWxwnYoe8p2d2fcxOqtvAtJ72Rw.jpg"),
("Spider-Man: Into the Spider-Verse",2018,8.4,"Bob Persichetti",["Animation","Action"],["Shameik Moore","Jake Johnson","Hailee Steinfeld"],"iiZZdoQBEYBv6id8su7ImL0oCbD.jpg"),
("The Avengers",2012,8.0,"Joss Whedon",["Action","Sci-Fi"],["Robert Downey Jr.","Chris Evans","Scarlett Johansson"],"RYMX2wcKCBAr24UyPD7xwmjaTn.jpg"),
("Avengers: Endgame",2019,8.4,"Anthony Russo",["Action","Sci-Fi"],["Robert Downey Jr.","Chris Evans","Mark Ruffalo"],"or06FN3Dka5tukK1e9sl16pB3iy.jpg"),
("Iron Man",2008,7.9,"Jon Favreau",["Action","Sci-Fi"],["Robert Downey Jr.","Gwyneth Paltrow","Jeff Bridges"]," zQh5d2B8X3GZ5Y4x5W.jpg"),
("Black Panther",2018,7.3,"Ryan Coogler",["Action","Adventure"],["Chadwick Boseman","Michael B. Jordan","Lupita Nyong'o"],"uxzzxijgPIY7slzFvMotPv8wjKA.jpg"),
("Joker",2019,8.4,"Todd Phillips",["Crime","Drama"],["Joaquin Phoenix","Robert De Niro","Zazie Beetz"],"udDclJoHjfjb8Ekgsd4FDteOkCU.jpg"),
("Oppenheimer",2023,8.3,"Christopher Nolan",["Biography","Drama"],["Cillian Murphy","Emily Blunt","Robert Downey Jr."],"ptpr0kGAckfQkJeJIt8st5dglvd.jpg"),
("The Batman",2022,7.8,"Matt Reeves",["Action","Crime"],["Robert Pattinson","Zoë Kravitz","Paul Dano"],"74xQe0M5G6Y7s1p9.jpg"),
("Top Gun: Maverick",2022,8.2,"Joseph Kosinski",["Action","Drama"],["Tom Cruise","Miles Teller","Jennifer Connelly"],"62HCnUTziyWcpDaBO2i1DX17ljH.jpg"),
("Everything Everywhere All at Once",2022,7.8,"Daniel Kwan",["Sci-Fi","Comedy"],["Michelle Yeoh","Stephanie Hsu","Ke Huy Quan"],"w3LxiVYdWWRvEVdn5RYq6jIqkb1.jpg"),
("Get Out",2017,7.8,"Jordan Peele",["Horror","Thriller"],["Daniel Kaluuya","Allison Williams","Bradley Whitford"],"tFXcEcc9Lto8d3U0.jpg"),
("The Silence of the Lambs",1991,8.6,"Jonathan Demme",["Thriller","Crime"],["Jodie Foster","Anthony Hopkins","Scott Glenn"],"uS9m8OBk1A8eM9I042bx8XXpqAq.jpg"),
("The Green Mile",1999,8.6,"Frank Darabont",["Drama","Fantasy"],["Tom Hanks","Michael Clarke Duncan","David Morse"],"velWPhVMQeQKcxggNEU8YmIo52R.jpg"),
("Goodfellas",1990,8.7,"Martin Scorsese",["Crime","Drama"],["Ray Liotta","Robert De Niro","Joe Pesci"],"aKuFiU82s5ISJpGZp7YkIr3kCUd.jpg"),
("Saving Private Ryan",1998,8.6,"Steven Spielberg",["War","Drama"],["Tom Hanks","Matt Damon","Tom Sizemore"],"1wY4psJ5NVEhCuOYROwLH2XExM2.jpg"),
("Jurassic Park",1993,8.2,"Steven Spielberg",["Adventure","Sci-Fi"],["Sam Neill","Laura Dern","Jeff Goldblum"],"oU7Oq2kFAAlGqbU4VoAE36g4hoI.jpg"),
("Jaws",1975,8.1,"Steven Spielberg",["Thriller","Adventure"],["Roy Scheider","Robert Shaw","Richard Dreyfuss"],"lxM6kqilAdp dhqUl2biYp5frUxE.jpg"),
("Back to the Future",1985,8.5,"Robert Zemeckis",["Sci-Fi","Adventure"],["Michael J. Fox","Christopher Lloyd","Lea Thompson"],"f NOk8wZ6s3Q.jpg"),
("The Lion King",1994,8.5,"Roger Allers",["Animation","Drama"],["Matthew Broderick","Jeremy Irons","James Earl Jones"],"sKCr78MXSLixwmZ8DyJLrpMsd15.jpg"),
("Spirited Away",2001,8.6,"Hayao Miyazaki",["Animation","Fantasy"],["Rumi Hiiragi","Miyu Irino","Mari Natsuki"],"39wmItIWsg5sZMyRUHLkWBcuVCM.jpg"),
("Your Name",2016,8.4,"Makoto Shinkai",["Animation","Romance"],["Ryunosuke Kamiki","Mone Kamishiraishi"],"q719jXXEzOoYaps6pUM8XlKc7g.jpg"),
("Coco",2017,8.4,"Lee Unkrich",["Animation","Family"],["Anthony Gonzalez","Gael García Bernal","Benjamin Bratt"],"gGEsBPAijhVUFoiNpgZXqRVWJt2.jpg"),
("Toy Story",1995,8.3,"John Lasseter",["Animation","Comedy"],["Tom Hanks","Tim Allen","Don Rickles"],"uXDfjJbdP4ijW5hWSBrPrlKpxab.jpg"),
("Finding Nemo",2003,8.2,"Andrew Stanton",["Animation","Adventure"],["Albert Brooks","Ellen DeGeneres","Alexander Gould"],"eHuGQ10FUzK1mdOY69wF5pGgEf5.jpg"),
("Up",2009,8.3,"Pete Docter",["Animation","Adventure"],["Ed Asner","Jordan Nagai","Christopher Plummer"],"vpbaStTMt8qq s8s.jpg"),
("The Incredibles",2004,8.0,"Brad Bird",["Animation","Action"],["Craig T. Nelson","Holly Hunter","Samuel L. Jackson"],"2LqaLgk4Z226KkgPJuiOQ58wvrm.jpg"),
("The Imitation Game",2014,8.0,"Morten Tyldum",["Biography","Drama"],["Benedict Cumberbatch","Keira Knightley","Matthew Goode"],"zSqJ1qFq8NXFfi7JeIYMlzyR0dx.jpg"),
("Slumdog Millionaire",2008,8.0,"Danny Boyle",["Drama","Romance"],["Dev Patel","Freida Pinto","Anil Kapoor"],"5leCCi7ZF0CawAfM1X8X8H8Q.jpg"),
("3 Idiots",2009,8.4,"Rajkumar Hirani",["Comedy","Drama"],["Aamir Khan","R. Madhavan","Sharman Joshi"],"66A9MqXOyVFCssoloscw79z8Tew.jpg"),
("Dangal",2016,8.3,"Nitesh Tiwari",["Biography","Drama"],["Aamir Khan","Sakshi Tanwar","Fatima Sana Shaikh"],"cJRPOLEey7l3yxYQ5UuCXdQ3JfN.jpg"),
]
GENRE_NOTE = {
"Sci-Fi":"speculative ideas and the consequences of technology, science or unfamiliar worlds",
"Drama":"character choices, emotional stakes and relationships under pressure",
"Action":"physical danger, urgent confrontations and momentum-driven set pieces",
"Crime":"law, loyalty and the moral compromises of people operating outside it",
"Thriller":"suspense, uncertainty and escalating danger",
"Adventure":"a journey into unfamiliar places where courage and ingenuity matter",
"Romance":"intimacy, connection and the obstacles that complicate love",
"Fantasy":"mythic settings, extraordinary forces and questions of identity",
"Animation":"expressive visual storytelling designed for a broad audience",
"Comedy":"humour emerging from personality, timing and unexpected situations",
"Biography":"real-life events shaped into a portrait of ambition and consequence",
"War":"the human cost of conflict, duty and survival",
"Horror":"fear, vulnerability and the unsettling unknown",
"Music":"creative ambition and the emotional force of performance",
"Western":"frontier justice, survival and competing codes of honour",
"Family":"bonds, belonging and lessons shared across generations",
}
KNOWN_POSTERS = {
    "Inception": "oYuLEt3zVCKq57qu2F8dT7NIa6f",
    "Interstellar": "gEU2QniE6E77NI6lCU6MxlNBvIx",
    "The Dark Knight": "qJ2tW6WMUDux911r6m7haRef0WH",
    "The Matrix": "f89U3ADr1oiB1s9GkdPOEpXUk5H",
    "Titanic": "9xjZS2rlVxm8SFx8kPC3aIGCOYQ",
    "The Godfather": "3bhkrj58Vtu7enYsRolD1fZdja1",
    "Pulp Fiction": "d5iIlFn5s0ImszYzBPb8JPIfbXD",
}
def build_catalog():
    result=[]
    for title,year,rating,director,genres,cast,_poster in MOVIES:
        primary=GENRE_NOTE.get(genres[0], "human choices and unexpected consequences")
        secondary=GENRE_NOTE.get(genres[1], "relationships that shape the story") if len(genres)>1 else "the bonds between people"
        description=(f"{title} is a {year} film directed by {director}. "
        f"Its story explores {primary}, while {secondary} gives the characters' choices added weight. "
        f"The central conflict places its characters under pressure and asks what they are willing to risk, protect or leave behind. "
        f"Rather than relying only on spectacle, the film uses its setting and relationships to develop its themes. "
        f"The cast includes {', '.join(cast)}. Their characters bring contrasting motives and perspectives to the events, "
        f"creating the connections that drive the narrative. "
        f"Blending {', '.join(genres).lower()}, {title} may appeal to viewers interested in character-led stories, "
        f"strong performances and memorable cinematic worlds.")
        poster_id=KNOWN_POSTERS.get(title)
        result.append({"title":title,"release_year":year,"rating":rating,"description":description,
          "poster_url":("https://image.tmdb.org/t/p/w500/"+poster_id+".jpg") if poster_id else "",
          "director":director,"actors":cast,"genres":genres})
    return result
