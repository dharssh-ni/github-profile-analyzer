import requests

username = input("Enter GitHub username: ")

token = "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"

url = f"https://api.github.com/users/{username}"

headers = {
    "Authorization": f"token {token}"
}

response = requests.get(url, headers=headers)

data = response.json()

print("\nGitHub Profile Analysis")
print("----------------------")
print("Name:", data.get("name"))
print("Public Repositories:", data.get("public_repos"))
print("Followers:", data.get("followers"))
print("Following:", data.get("following"))
print("Profile URL:", data.get("html_url"))