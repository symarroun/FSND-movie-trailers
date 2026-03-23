import media
import fav_movies_web

# Instances of my favorite movies:

# Deadpool movie: movie title, storyline, poster image and movie trailer
deadpool = media.Movie(
    "Deadpool",
    """Wade Wilson (Ryan Reynolds) is a former Special Forces
    operative who now works as a mercenary. His world comes
    crashing down when evil scientist Ajax (Ed Skrein)
    tortures, disfigures and transforms him into Deadpool.
    The rogue experiment leaves Deadpool with accelerated
    healing powers and a twisted sense of humor. With help
    from mutant allies Colossus and Negasonic Teenage
    Warhead (Brianna Hildebrand), Deadpool uses his new
    skills to hunt down the man who nearly destroyed
    his life.""",
    "https://www.flickeringmyth.com/wp-content/uploads/2016/01/Deadpool-poster-1.jpg",
    "https://www.youtube.com/watch?v=Xithigfg7dA"
)

# Focus movie: movie title, storyline, poster image and movie trailer
focus = media.Movie(
    "Focus",
    """Nicky (Will Smith), a veteran con artist, takes a
    novice named Jess (Margot Robbie) under his wing. While
    Nicky teaches Jess the tricks of the trade, the pair
    become romantically involved; but, when Jess gets
    uncomfortably close, Nicky ends their relationship.""",
    "https://upload.wikimedia.org/wikipedia/en/b/b8/Focus_2015_film_poster.jpg",
    "https://www.youtube.com/watch?v=MxCRgtdAuBo"
)

# Mechanic: Resurrection movie: movie title, storyline, poster image and
# movie trailer
mechanic = media.Movie(
    "Mechanic: Resurrection",
    """Living under cover in Brazil, master assassin Arthur
    Bishop (Jason Statham) springs back into action after an
    old enemy (Sam Hazeldine) kidnaps the woman (Jessica Alba)
    he loves. To save her life, Bishop must kill an
    imprisoned African warlord, a human trafficker (Toby
    Eddington) and an arms dealer (Tommy Lee Jones), all
    while making the deaths look like accidents.""",
    "https://images-na.ssl-images-amazon.com/images/M/MV5BMjYwODExNzUwMV5BMl5BanBnXkFtZTgwNTgwNjUyOTE@._V1_UY1200_CR90,0,630,1200_AL_.jpg",
    "https://www.youtube.com/watch?v=G-P3f_wDXvs"
)

# Enemy movie: movie title, storyline, poster image and movie trailer
enemy = media.Movie(
    "Enemy",
    """A mild-mannered college professor (Jake Gyllenhaal)
    discovers a look-alike actor and delves into the other
    man's private affairs.""",
    "https://www.impawards.com/intl/misc/2014/posters/enemy.jpg",
    "https://www.youtube.com/watch?v=FJuaAWrgoUY"
)

# Wonder Woman movie: movie title, storyline, poster image and movie trailer
wonder_woman = media.Movie(
    "Wonder Woman",
    """Before she was Wonder Woman (Gal Gadot), she was
    Diana, princess of the Amazons, trained to be an
    unconquerable warrior. Raised on a sheltered island
    paradise, Diana meets an American pilot (Chris Pine)
    who tells her about the massive conflict raging in the
    outside world. Convinced she can stop the threat, Diana
    leaves her home for the first time and discovers her
    full powers and true destiny.""",
    "https://cdn2-www.comingsoon.net/assets/uploads/gallery/wonder-woman/wwposter5.jpg",
    "https://www.youtube.com/watch?v=1Q8fG0TtVAY"
)

# Ghost in the Shell movie: movie title, storyline, poster image and
# movie trailer
ghost_in_the_shell = media.Movie(
    "Ghost in the Shell",
    """In the near future, Major is the first of her kind:
    a human who is cyber-enhanced to be a perfect soldier
    devoted to stopping the world's most dangerous criminals.
    When terrorism reaches a new level that includes the
    ability to hack into people's minds and control them,
    Major is uniquely qualified to stop it. As she prepares
    to face a new enemy, Major discovers that her life was
    stolen instead of saved.""",
    "https://cdn2-www.comingsoon.net/assets/uploads/gallery/ghost-in-the-shell/ghostinshellposter.jpg",
    "https://www.youtube.com/watch?v=G4VmJcZR0Yg"
)

# All instances grouped together in a list
movies = [
    deadpool,
    focus,
    mechanic,
    enemy,
    wonder_woman,
    ghost_in_the_shell
]

# Generate and open the HTML page via fav_movies_web.py
fav_movies_web.open_movies_page(movies)
