import requests

query = input("What type of news are you interested in today? ")

api = "cc7cf44b2e044a26973124e4f65399e2"

# Use 'top-headlines' instead of 'everything' (works in free plan)
url = f"https://newsapi.org/v2/top-headlines?q={query}&language=en&apiKey={api}"

print(f"\nFetching news about: {query}\n")

r = requests.get(url)
data = r.json()

# Debugging info
if data.get("status") != "ok":
    print("❌ Error:", data.get("message", "Unknown error from API"))
else:
    articles = data.get("articles", [])
    if not articles:
        print("⚠️ No articles found for your search. Try another keyword.")
    else:
        for index, article in enumerate(articles, start=1):
            print(f"{index}. 📰 {article['title']}")
            print(article["url"])
            print("-" * 60)
