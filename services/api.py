# External API integrations for Entertainment Tracker
import requests
API_KEY = "1cc8efc66c6a8567eb0f29a2aa7b43bf"
def fetch_data(title):
    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={title}"
    response = requests.get(url, timeout=10)
    if response.status_code==200:
        data=response.json()
        return data
    return False
def desc(title):
    data=fetch_data(title)
    details={"title":data['results'][0]['title'],"desc":data['results'][0]['overview'],"image":f"https://image.tmdb.org/t/p/w500{data['results'][0]['poster_path']}"}
    return details
# a=desc("avatar")
# print(a)
