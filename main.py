import praw
import requests
import os

# 1. Reddit API credentials
reddit = praw.Reddit(
    client_id=os.getenv('REDDIT_CLIENT_ID'),
    client_secret=os.getenv('REDDIT_CLIENT_SECRET'),
    user_agent=os.getenv('REDDIT_USER_AGENT')
)

# 2. Subreddit and save folder
subreddit_name = 'wallpapers'
save_folder = 'Reddit_Wallpapers'
os.makedirs(save_folder, exist_ok=True)

# 3. Number of posts to fetch
num_posts = 50

# 4. Fetch top posts and download images
subreddit = reddit.subreddit(subreddit_name)
for submission in subreddit.top(limit=num_posts):
    url = submission.url
    if url.endswith(('.jpg', '.png', '.jpeg')):
        response = requests.get(url)
        filename = os.path.join(save_folder, url.split('/')[-1])
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"Downloaded: {filename}")

print("Done!")
