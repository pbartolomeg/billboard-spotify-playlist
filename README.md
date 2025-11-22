# Billboard Hot 100 Spotify Playlist

This project automatically creates a Spotify playlist of the **Billboard Hot 100 songs**. It scrapes the latest chart from [Billboard](https://www.billboard.com/charts/hot-100/) and adds the tracks to your Spotify account using the [Spotipy](https://spotipy.readthedocs.io/) library.

> Inspired by the **100 Days of Code: The Complete Python Pro Bootcamp** challenge by Angela Yu, with improvements in **object-oriented programming (OOP)** for better structure and maintainability.

---

## Features

- Scrapes the Billboard Hot 100 chart for **song titles and artists**.
- Searches Spotify for each track.
- Creates a **private Spotify playlist** and adds all found tracks.
- Handles songs not found on Spotify gracefully.
- Uses **OOP principles** to separate scraping, data representation, and Spotify integration.

---

### How it Works

1. **BillboardScraper**
   - Fetches the Billboard webpage.
   - Parses song titles and artist names.
   - Returns a list of `Song` objects.

2. **Song**
   - Simple data class to represent a song with `title` and `artist`.

3. **SpotifyClient**
   - Authenticates using Spotify API credentials.
   - Searches Spotify for each `Song`.
   - Creates a private playlist and adds tracks.

## Setup

1. **Clone the repository**
   
```bash
git clone https://github.com/pbartolomeg/billboard-spotify-playlist.git
cd billboard-spotify-playlist
```

2. **Create a virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
```
3. **Install dependencies**
```bash
  pip install -r requirements.txt
```

4 **Set up Spotify API credentials**
   * Create a Spotify Developer account and register an app: [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
   * Add the following to a .env file in the project root:
       ```bash
        SPOTIFY_CLIENT_ID=your_client_id
        SPOTIFY_SECRET=your_client_secret
        SPOTIFY_REDIRECT_URL=http://localhost:8888/callback
       ```

## Usage
```bash 
python src/main.py
```
The script will create a private Spotify playlist named “TOP 100 Billboard” and add all found tracks.

## Dependencies
* BeautifulSoup4
* Requests 
* Spotipy 
* python-dotenv

## Notes
* Songs not found on Spotify will be skipped.
* This is a personal project / portfolio piece and uses OOP best practices for maintainable Python code.

## Future Improvements
* Better error handling for missing songs or failed API calls.
* Use logging instead of print statements.
* Unit tests for Billboard scraping and Spotify integration.