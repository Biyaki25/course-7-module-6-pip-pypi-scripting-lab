import requests

from lib.generate_log import generate_log


def fetch_data(url="https://jsonplaceholder.typicode.com/posts/1"):
    """Fetch a JSON post from the API; return {} on failure."""
    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException as error:
        print(f"Request failed: {error}")
        return {}
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)
    generate_log([f"Fetched post title: {title}"])
