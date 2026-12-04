import json
import requests

USERNAME = "kashif2008kk-star"
BASE_URL = "https://api.github.com"

def fetch_github_data(username):
    try:
        user_resp = requests.get(f"{BASE_URL}/users/{username}", timeout=10)
        if user_resp.status_code == 404:
            print(f"Error 404: GitHub user '{username}' not found.")
            return
        user_resp.raise_for_status()
        user_data = user_resp.json()

        repos_resp = requests.get(
            f"{BASE_URL}/users/{username}/repos",
            params={"sort": "updated", "per_page": 5},
            timeout=10
        )
        repos_resp.raise_for_status()
        repos_data = repos_resp.json()

        output = {
            "profile": {
                "name": user_data.get("name"),
                "login": user_data.get("login"),
                "bio": user_data.get("bio"),
                "public_repos": user_data.get("public_repos"),
                "followers": user_data.get("followers"),
                "following": user_data.get("following"),
                "profile_url": user_data.get("html_url")
            },
            "top_5_recent_repos": [
                {
                    "name": repo.get("name"),
                    "description": repo.get("description"),
                    "language": repo.get("language"),
                    "stars": repo.get("stargazers_count"),
                    "updated_at": repo.get("updated_at"),
                    "url": repo.get("html_url")
                }
                for repo in repos_data
            ]
        }

        with open("API/github_data.json", "w", encoding="utf-8") as f:
            json.dump(output, f, indent=4)

        print("=== GitHub Profile Summary ===")
        print(f"Name         : {output['profile']['name']}")
        print(f"Username     : {output['profile']['login']}")
        print(f"Public Repos : {output['profile']['public_repos']}")
        print(f"Followers    : {output['profile']['followers']}")
        print("\n=== Top 5 Recently Updated Repos ===")
        for repo in output["top_5_recent_repos"]:
            print(f"- {repo['name']} ({repo['language'] or 'N/A'}) | Stars: {repo['stars']}")
        print("\nSaved data to API/github_data.json")

    except requests.exceptions.RequestException as e:
        print(f"Network or HTTP error occurred: {e}")

if __name__ == "__main__":
    fetch_github_data(USERNAME)
