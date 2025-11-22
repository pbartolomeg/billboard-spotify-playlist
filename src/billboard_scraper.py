import requests
from bs4 import BeautifulSoup
from song import Song

URL = "https://www.billboard.com/charts/hot-100"

"""Fetches the Billboard webpage, extracts title/artist, returns song objects. """
class BillboardScraper:

    def __init__(self):
        self.header = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
        }
        self.url = URL

    def fetch_page(self):

        """returns raw HTML"""
        response = requests.get(url=self.url, headers=self.header)
        response.raise_for_status()
        raw_html = response.text
        return raw_html

    def parse(self, raw_html):

        """Returns a list of dict of songs and artist. Example:
        dict = [
        {'artist': 'Taylor Swift', 'song': 'The Fate Of Ophelia'},
        {'artist': 'HUNTR/X: EJAE, Audrey Nuna & REI AMI', 'song': 'Golden'}
    ] """

        soup = BeautifulSoup(raw_html, "html.parser")

        ### FIND SONGS ###
        song_titles = soup.select("li ul li h3")
        song_list = [songs.get_text().strip() for songs in song_titles]

        ## FIND ARTISTS ###
        song_artists = soup.select("span.a-no-trucate")
        song_artists_new = []

        """Billboard puts the artist name in two different places depending on the song:
        CASE 1 — Artist wrapped in <a>
        <span><a href="">Taylor Swift</a></span>

        CASE 2 — Artist is plain text inside <span> (no <a>)
        <span>HUNTR/X: EJAE, Audrey Nuna & REI AMI</span>"""

        for span in song_artists:
            if span.find("a"):
                song_artists_new.append(span.get_text().strip())
            else:
                song_artists_new.append(span.get_text().strip())

        songs_and_artist = []
        for idx, item in enumerate(song_list):
            # print(f"{idx} - {item}")
            songs_and_artist.append({
                "artist": song_artists_new[idx],
                "song": item
            })

        return songs_and_artist


    def get_songs(self):

        """
        1. calls fetch_page
        2. calls parse
        3. converts dicts → Song objects
        4. returns list of Song"""

        website = self.fetch_page()
        song_artists = self.parse(website)

        songs = []
        for a in song_artists:
            song_object = Song(a["song"], a["artist"])
            songs.append(song_object)

        return songs


