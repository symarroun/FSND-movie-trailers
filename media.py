import webbrowser


class Movie:
    """Represents a movie with a title, storyline, poster image, and trailer."""

    def __init__(self, movie_title, movie_storyline, poster_image,
                 trailer_youtube):
        """Initialize a Movie instance.

        Args:
            movie_title: Title of the movie.
            movie_storyline: Brief plot summary.
            poster_image: URL to the movie poster image.
            trailer_youtube: YouTube URL for the movie trailer.
        """
        self.title = movie_title
        self.storyline = movie_storyline
        self.poster_image_url = poster_image
        self.trailer_youtube_url = trailer_youtube

    def show_trailer(self):
        """Open the movie trailer in the default web browser."""
        webbrowser.open(self.trailer_youtube_url)
