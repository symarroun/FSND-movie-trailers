import webbrowser
import os
import re
import html


# Styles and scripting for the page
main_page_head = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Safioo Movie Trailers!</title>

    <!-- Bootstrap 5 -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css">
    <!-- jQuery 3 (used for tile animation) -->
    <script src="https://code.jquery.com/jquery-3.7.1.min.js"></script>
    <!-- Bootstrap 5 bundle (includes Popper) -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
    <style type="text/css" media="screen">
        body {
            padding-top: 80px;
            background-color: #f8f9fa;
        }
        #trailer .modal-dialog {
            margin-top: 200px;
            width: 640px;
            max-width: 640px;
        }
        .movie-tile {
            margin-bottom: 20px;
            padding-top: 20px;
            border-radius: 8px;
            transition: background-color 0.2s ease;
        }
        .movie-tile:hover {
            background-color: #e9ecef;
            cursor: pointer;
        }
        .movie-tile img {
            border-radius: 4px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
        }
        .scale-media {
            padding-bottom: 56.25%;
            position: relative;
        }
        .scale-media iframe {
            border: none;
            height: 100%;
            position: absolute;
            width: 100%;
            left: 0;
            top: 0;
            background-color: black;
        }
    </style>
    <script type="text/javascript" charset="utf-8">
        document.addEventListener('DOMContentLoaded', function () {
            var trailerModal = document.getElementById('trailer');

            // Clear the video when the modal is closed
            trailerModal.addEventListener('hidden.bs.modal', function () {
                document.getElementById('trailer-video-container').innerHTML = '';
            });

            // Start playing the video when the modal opens
            trailerModal.addEventListener('show.bs.modal', function (event) {
                var tile = event.relatedTarget;
                var trailerYouTubeId = tile.getAttribute('data-trailer-youtube-id');
                var sourceUrl = 'https://www.youtube.com/embed/' + trailerYouTubeId + '?autoplay=1';
                var container = document.getElementById('trailer-video-container');
                var iframe = document.createElement('iframe');
                iframe.id = 'trailer-video';
                iframe.src = sourceUrl;
                iframe.frameBorder = '0';
                iframe.allow = 'autoplay; encrypted-media; fullscreen';
                container.innerHTML = '';
                container.appendChild(iframe);
            });
        });

        // Animate in the movie tiles when the page loads
        $(document).ready(function () {
            $('.movie-tile').hide().first().show('fast', function showNext() {
                $(this).next('div').show('fast', showNext);
            });
        });
    </script>
</head>
'''


# The main page layout and title bar
main_page_content = '''
  <body>
    <!-- Trailer Video Modal -->
    <div class="modal fade" id="trailer" tabindex="-1" aria-hidden="true">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header border-0 pb-0">
            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
          </div>
          <div class="modal-body pt-0">
            <div class="scale-media" id="trailer-video-container">
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Navigation Bar -->
    <nav class="navbar navbar-dark bg-dark fixed-top">
      <div class="container">
        <a class="navbar-brand" href="#">Safioo Favorite Movie Trailers</a>
      </div>
    </nav>

    <!-- Movie Grid -->
    <div class="container">
      <div class="row">
        {movie_tiles}
      </div>
    </div>
  </body>
</html>
'''


# A single movie entry HTML template
movie_tile_content = '''
<div class="col-md-6 col-lg-4 movie-tile text-center"
     data-trailer-youtube-id="{trailer_youtube_id}"
     data-bs-toggle="modal"
     data-bs-target="#trailer">
    <img src="{poster_image_url}" width="220" height="342" alt="{movie_title} poster">
    <h2>{movie_title}</h2>
</div>
'''


def create_movie_tiles_content(movies):
    """Generate HTML tile markup for each movie in the list."""
    content = ''
    for movie in movies:
        # Extract the YouTube video ID from the URL
        youtube_id_match = re.search(
            r'(?<=v=)[^&#]+', movie.trailer_youtube_url)
        youtube_id_match = youtube_id_match or re.search(
            r'(?<=be/)[^&#]+', movie.trailer_youtube_url)
        trailer_youtube_id = (youtube_id_match.group(0) if youtube_id_match
                              else '')

        # Append the tile for the movie with escaped content
        content += movie_tile_content.format(
            movie_title=html.escape(movie.title),
            poster_image_url=html.escape(movie.poster_image_url),
            trailer_youtube_id=html.escape(trailer_youtube_id)
        )
    return content


def open_movies_page(movies):
    """Generate the movies HTML page and open it in the default browser."""
    output_path = os.path.abspath('fav_movies_web.html')

    rendered_content = main_page_content.format(
        movie_tiles=create_movie_tiles_content(movies))

    try:
        with open(output_path, 'w', encoding='utf-8') as output_file:
            output_file.write(main_page_head + rendered_content)
    except IOError as e:
        print("Error writing output file: {}".format(e))
        return

    # Open the output file in the browser (in a new tab, if possible)
    webbrowser.open('file://' + output_path, new=2)
