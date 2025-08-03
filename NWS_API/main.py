import requests

#pleass refer to https://newsapi.org/docs/endpoints/everything for more details
# Make sure to replace 'your_api_key' with your actual NewsAPI key.

api_key = "your_api_key"
query = input("Enter a type of news you want: ")

url = f"https://newsapi.org/v2/everything?q={query}&apiKey={api_key}"

response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    articles = data["articles"]
    
    if articles:
        for index, article in enumerate(articles):
            title = article.get("title")
            # description = article.get("description")
            url = article.get("url")
            print(f"{index + 1} Title: {title}, URL: {url}\n")
            print("\n--------------------------------------------------\n")
    else:
        print("No articles found.") 

