
import requests

BASE_URL = "http://127.0.0.1:5000/mahasiswa"


# GET: Mengambil semua mahasiswa
def ambil_semua():
    try:
        response = requests.get(BASE_URL, timeout=10)

        if response.status_code == 200:
            data = response.json()

            print("\n=== DAFTAR MAHASISWA ===")
            for mhs in data:
                print(f"ID      : {mhs['id']}")
                print(f"Nama    : {mhs['nama']}")
                print(f"NIM     : {mhs['nim']}")
                print(f"Jurusan : {mhs['jurusan']}")
                print("------------------------")
        else:
            print("Gagal mengambil data.")

    except requests.exceptions.RequestException:
        print("Error: Server API belum berjalan.")


# GET: Mengambil satu mahasiswa berdasarkan ID
def ambil_satu(id):
    try:
        response = requests.get(
            f"{BASE_URL}/{id}", timeout=10
        )

        if response.status_code == 200:
            data = response.json()

            print("\n=== DATA MAHASISWA ===")
            print(f"ID      : {data['id']}")
            print(f"Nama    : {data['nama']}")
            print(f"NIM     : {data['nim']}")
            print(f"Jurusan : {data['jurusan']}")

        elif response.status_code == 404:
            print("Mahasiswa tidak ditemukan.")

    except requests.exceptions.RequestException:
        print("Error: Server API belum berjalan.")

def tambah_mahasiswa():
    print("\n=== TAMBAH MAHASISWA ===")

    nama = input("Masukkan nama: ").strip()
    nim = input("Masukkan NIM: ").strip()
    jurusan = input("Masukkan jurusan: ").strip()

    data = {
        "nama": nama,
        "nim": nim,
        "jurusan": jurusan
    }

    try:
        response = requests.post(
            BASE_URL,
            json=data,
            timeout=10
        )

        if response.status_code == 201:
            hasil = response.json()

            print("\nMahasiswa berhasil ditambahkan!")
            print("Data mahasiswa:")
            print(f"ID      : {hasil['data']['id']}")
            print(f"Nama    : {hasil['data']['nama']}")
            print(f"NIM     : {hasil['data']['nim']}")
            print(f"Jurusan : {hasil['data']['jurusan']}")

        elif response.status_code == 400:
            print("Gagal: Nama dan NIM wajib diisi.")

        else:
            print("Gagal menambahkan mahasiswa.")
            print(response.text)

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")


# DELETE: Menghapus mahasiswa
def hapus_mahasiswa(id):
    try:
        response = requests.delete(
            f"{BASE_URL}/{id}", timeout=10
        )

        if response.status_code == 200:
            print("Mahasiswa berhasil dihapus.")

        elif response.status_code == 404:
            print("Mahasiswa tidak ditemukan.")

    except requests.exceptions.RequestException:
        print("Error: Server API belum berjalan.")


# Program utama
def main():
    while True:
        print("\n===== MENU DATA MAHASISWA =====")
        print("1. Lihat semua mahasiswa")
        print("2. Cari mahasiswa berdasarkan ID")
        print("3. Tambah mahasiswa")
        print("4. Hapus mahasiswa")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            ambil_semua()

        elif pilihan == "2":
            id = input("Masukkan ID mahasiswa: ")
            if id.isdigit():
                ambil_satu(id)
            else:
                print("ID harus berupa angka.")

        elif pilihan == "3":
            tambah_mahasiswa()

        elif pilihan == "4":
            id = input("Masukkan ID yang ingin dihapus: ")
            if id.isdigit():
                hapus_mahasiswa(id)
            else:
                print("ID harus berupa angka.")

        elif pilihan == "5":
            print("Program selesai. Terima kasih!")
            break

        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
