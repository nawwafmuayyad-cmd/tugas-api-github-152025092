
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


def main():
    username = input("Masukkan username GitHub: ")

    # Mengambil data profil pengguna
    data = ambil_user(username)

    if data is None:
        print("User GitHub tidak ditemukan.")
        return

    # Menampilkan profil pengguna
    tampilkan_profil(data)

    # Mengambil daftar repository
    repos = ambil_repo(username)

    if repos is None:
        print("Gagal mengambil daftar repository.")
        return

    print("\n===== 5 REPOSITORY PERTAMA =====")

    if len(repos) == 0:
        print("Pengguna belum memiliki repository publik.")
    else:
        for i, repo in enumerate(repos[:5], start=1):
            print(f"\n{i}. Nama       : {repo['name']}")
            print(f"   Bahasa     : {repo['language']}")

    print("\n===== SELESAI =====")


if __name__ == "__main__":
    main()
