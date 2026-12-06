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

if __name__ == "__main__":

    username = input("Masukkan username GitHub: ")

    # Mengambil data profil
    data = ambil_user(username)

    if data is None:
        print("User tidak ditemukan!")
    else:
        # Menampilkan profil
        tampilkan_profil(data)

        # Mengambil daftar repository
        repos = ambil_repo(username)

        print("\n===== DAFTAR REPOSITORY =====")

        if repos is None:
            print("Gagal mengambil daftar repository.")
        elif len(repos) == 0:
            print("Pengguna belum memiliki repository publik.")
        else:
            for repo in repos[:5]:
                print(f"Nama Repository : {repo['name']}")
                print(f"Bahasa          : {repo['language']}")
                print("-----------------------------")