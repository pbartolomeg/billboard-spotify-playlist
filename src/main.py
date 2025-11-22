from billboard_scraper import BillboardScraper
from spotify_client import SpotifyClient


def main():
    billboard_scraper = BillboardScraper()
    spotify_client = SpotifyClient()
    uris = spotify_client.get_uris_songs(billboard_scraper.get_songs())
    playlist_id = spotify_client.create_playlist("TOP 100 BillBoard")
    spotify_client.add_songs_playlist(playlist_id,uris)

if __name__ == "__main__":
    main()