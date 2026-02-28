from pprint import pprint
from bs4 import BeautifulSoup
import os
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
load_dotenv()
SPOTIFY_USERNAME = os.getenv("SPOTIFY_USERNAME")

travel_date = str(input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: \n"))
header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) Gecko/20100101 Firefox/131.0"}
response = requests.get(url=f"https://www.billboard.com/charts/hot-100/{travel_date}",headers=header)
soup = BeautifulSoup(response.text,"html.parser")
music_list = [title.getText().strip() for title in soup.select("li ul li h3")]
print(music_list)

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        scope="playlist-modify-private",
        redirect_uri="https://example.com/",
        client_id="78d471e4a37941a39c462e9276d4b493",
        client_secret="20a151b2ec90473c93cfeb5639dab1b2",
        show_dialog=True,
        cache_path="token.txt",
        username=SPOTIFY_USERNAME,
    )
)
user_id = sp.current_user()["id"]
song_uris = []
year = travel_date.split("-")[0]
for song in music_list:
    result = sp.search(q=f"track:{song} year:{year}", type="track")

    try:
        uri = result["tracks"]["items"][0]["uri"]
        song_uris.append(uri)
    except IndexError:
        print(f"{song} doesn't exist in Spotify. Skipped.")

playlist = sp.user_playlist_create(user=user_id,name=f"{travel_date} Billboard 100",public=False,collaborative=False,description="")
sp.playlist_add_items(playlist_id=playlist["id"],items=song_uris)
