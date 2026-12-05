
import requests


def ambil_user(username):
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()
        else:
            return None

    except requests.exceptions.RequestException:
        return None


def tampilkan_profil(data):
    print("\n===== PROFIL GITHUB =====")
    print(f"Username       : {data['login']}")
    print(f"Nama           : {data['name']}")
    print(f"Public Repos   : {data['public_repos']}")
    print(f"Followers      : {data['followers']}")
    print(f"Following      : {data['following']}")
    print(f"Dibuat Pada    : {data['created_at']}")
    print("=========================")


def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()
        else:
            return None

    except requests.exceptions.RequestException:
        return None
