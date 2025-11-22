import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from song import Song

# Load environment variables from .env file
load_dotenv()

class SpotifyClient:

    def __init__(self):
         self.sp = spotipy.Spotify(
            auth_manager=SpotifyOAuth(
                client_id=os.environ.get("SPOTIFY_CLIENT_ID"),
                client_secret=os.environ.get("SPOTIFY_SECRET"),
                redirect_uri=os.environ.get("SPOTIFY_REDIRECT_URL"),
                scope="playlist-modify-private"))


    def get_current_user_id(self):
        return  self.sp.current_user()["id"]

    def search_song(self,song: Song):
        q = f'track:"{song.title}" artist:"{song.artist}"'
        try:
            request = self.sp.search(q=q, limit=1, offset=0, type="track")
            return request["tracks"]["items"][0]["uri"]
        except IndexError:
            print(f"{song.title} by {song.artist} was not found.Skipped...")


    def get_uris_songs(self,songs: list[Song]):
        ### ALL SONGS FROM billboard
        songs_uri = []
        for song in songs:
            uri  = self.search_song(song)
            if uri:
                songs_uri.append(uri)

        return songs_uri

    def create_playlist(self, play_list_name):

        """It returns the playList ID, otherwise return False"""
        try:
            create_playlist = self.sp.user_playlist_create(user=self.get_current_user_id(), name=play_list_name,public=False,collaborative=False,description="Playlist created from Top 100 BillBoard")
            # pprint(create_playlist)
            return create_playlist["id"]
        except Exception as e:
            print ("Unable to create playlist: ",e )

    def add_songs_playlist(self,playlist_id,songs_uris):
        self.sp.playlist_add_items(playlist_id=playlist_id,items=songs_uris)
        print (f'Songs have been added successfully! Enjoy')