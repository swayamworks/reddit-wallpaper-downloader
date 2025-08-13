# Reddit Wallpaper Downloader

A Python script to automatically download wallpapers from Reddit’s r/wallpapers subreddit.

---

## Features

- Downloads top posts from r/wallpapers
- Saves images in a local folder
- Simple and easy-to-use Python script

---

## Requirements

- Python 3.x
- PRAW library
- Requests library
- Reddit API credentials (`client_id`, `client_secret`, `user_agent`)

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/reddit-wallpaper-downloader.git
```

2. Navigate to the folder:

```bash
cd reddit-wallpaper-downloader
```

3. Install required libraries:

```bash
pip install praw requests
```

---

## Setup Reddit API

1. Go to [Reddit Apps](https://www.reddit.com/prefs/apps) and create a new **script** app.
2. Copy your `client_id` and `client_secret`.
3. Set a `user_agent` (e.g., `WallpaperDownloader/0.1 by YourName`).
4. Replace the placeholders in `pinterest_project.py`:

```python
reddit = praw.Reddit(
    client_id='YOUR_CLIENT_ID',
    client_secret='YOUR_CLIENT_SECRET',
    user_agent='WallpaperDownloader/0.1 by YourName'
)
```

---

## Usage

Run the script:

```bash
python pinterest_project.py
```

The wallpapers will be saved in a folder called `Reddit_Wallpapers` (or your specified folder).

---

## Notes

- The script only downloads posts with direct image links (`.jpg`, `.png`, `.jpeg`).
- You can increase `num_posts` in the script to download more wallpapers.
- Future improvements can include handling Imgur albums and Reddit galleries.

