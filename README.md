# Spotify Billboard Time Machine

## Overview
This application takes you back in time by creating a Spotify playlist of the Billboard Hot 100 chart from any specific date in history! Simply enter a date (in `YYYY-MM-DD` format), and the app will automatically scrape the Billboard Hot 100 for that week, search for the songs on Spotify, and compile them into a brand new private playlist right on your Spotify account.

## Requirements

Before starting, ensure that you have [**uv**](https://docs.astral.sh/uv/) installed. `uv` is a blazing-fast Python package installer and resolver.

## Setup Instructions

### 1. Clone the repository
First, clone this repository to your local machine and navigate into the project directory:

```bash
git clone https://github.com/Alexargyros00/SpotifyPlaylist.git
cd SpotifyPlaylist
```


### 2. Download Dependencies with `uv`
This project relies on `uv` to manage dependencies. Run the following command in the project directory to install all required dependencies (this reads `pyproject.toml` and creates the environment for you):

```bash
uv sync
```

### 3. Setup Spotify Configurations
The project needs access to your Spotify account in order to create playlists. You need to set up two things:

1. **`.env` file**: Create a file named `.env` in the root folder of the project. Add your Spotify username to this file like so:
   ```env
   SPOTIFY_USERNAME=your_spotify_username
   ```

2. **`token.txt`**: The app uses a token to authenticate your Spotify account. You must take a token from Spotify and save it in the root folder as `token.txt`. 
   
   *(Note: The Spotipy library handles the authorization flow. If `token.txt` is missing or invalid, running the script will open your browser to log in to Spotify and it will automatically generate and save `token.txt` for you.)*

## Usage

Once everything is set up, you can run the program using:

```bash
uv run main.py
```

The terminal will prompt you for a date:
```text
Which year do you want to travel to? Type the date in this format YYYY-MM-DD:
```
Type your desired date (e.g., `2010-06-15`), hit Enter, and wait for the magic to happen. Check your Spotify account, and your new time-machine playlist will be waiting for you!
