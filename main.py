import requests


def ambil_user(MRaysa23):
    url = f"https://api.github.com/users/{MRaysa23}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()
        else:
            return None

    except requests.RequestException:
        return None

def ambil_repo(MRaysa23):
    url = f"https://api.github.com/users/{MRaysa23}/repos"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()
        else:
            return None

    except requests.RequestException:
        return None

def tampilkan_profil(data):
    print("\n===== GITHUB PROFILE =====")
    print(f"Username       : {data['login']}")
    print(f"Nama           : {data['name']}")
    print(f"Public Repos   : {data['public_repos']}")
    print(f"Followers      : {data['followers']}")
    print(f"Following      : {data['following']}")
    print(f"Created At     : {data['created_at']}")
    print("==========================")