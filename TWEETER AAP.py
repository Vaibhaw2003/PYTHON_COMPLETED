import tweepy

# Twitter API credentials
consumer_key = "your_consumer_key"
consumer_secret = "your_consumer_secret"
access_token = "your_access_token"
access_token_secret = "your_access_token_secret"

def authenticate_twitter_api():
    # Authenticate to Twitter
    auth = tweepy.OAuth1UserHandler(consumer_key, consumer_secret, access_token, access_token_secret)
    api = tweepy.API(auth)
    return api

def display_timeline(api):
    # Fetch and display the user's timeline
    print("User's Timeline:")
    timeline = api.home_timeline(count=10)  # Fetch 10 most recent tweets
    for tweet in timeline:
        print("-" * 50)
        print("Username:", tweet.user.screen_name)
        print("Tweet:", tweet.text)
        print("Retweets:", tweet.retweet_count)
        print("Favorites:", tweet.favorite_count)

if __name__ == "__main__":
    api = authenticate_twitter_api()
    display_timeline(api)