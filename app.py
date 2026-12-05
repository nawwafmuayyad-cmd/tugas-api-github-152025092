
from flask import Flask, jsonify, request

app = Flask(__name__)

# Data mahasiswa
mahasiswa = [
    {
        "id": 1,
        "nama": "Budi",
        "nim": "152024001",
        "jurusan": "Informatika"
    },
    {
        "id": 2,
        "nama": "Sari",
        "nim": "152024002",
        "jurusan": "Informatika"
    }
]


# GET: Menampilkan semua mahasiswa
@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
    return jsonify(mahasiswa), 200


# GET: Menampilkan mahasiswa berdasarkan ID
@app.route("/mahasiswa/<int:id>", methods=["GET"])
def satu_mahasiswa(id):
    for mhs in mahasiswa:
        if mhs["id"] == id:
            return jsonify(mhs), 200

    return jsonify({"pesan": "Mahasiswa tidak ditemukan"}), 404


# POST: Menambahkan mahasiswa
@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data = request.get_json()

    if not data or not data.get("nama") or not data.get("nim"):
        return jsonify({
            "pesan": "Nama dan NIM wajib diisi"
        }), 400

    id_baru = max(
        [mhs["id"] for mhs in mahasiswa],
        default=0
    ) + 1

    mahasiswa_baru = {
        "id": id_baru,
        "nama": data["nama"],
        "nim": data["nim"],
        "jurusan": data.get("jurusan", "")
    }

    mahasiswa.append(mahasiswa_baru)

    return jsonify({
        "pesan": "Mahasiswa berhasil ditambahkan",
        "data": mahasiswa_baru
    }), 201


# PUT: Memperbarui mahasiswa
@app.route("/mahasiswa/<int:id>", methods=["PUT"])
def ubah_mahasiswa(id):
    for mhs in mahasiswa:
        if mhs["id"] == id:
            data = request.get_json()

            if not data:
                return jsonify({
                    "pesan": "Data tidak boleh kosong"
                }), 400

            mhs["nama"] = data.get("nama", mhs["nama"])
            mhs["nim"] = data.get("nim", mhs["nim"])
            mhs["jurusan"] = data.get(
                "jurusan", mhs["jurusan"]
            )

            return jsonify({
                "pesan": "Data mahasiswa berhasil diperbarui",
                "data": mhs
            }), 200

    return jsonify({
        "pesan": "Mahasiswa tidak ditemukan"
    }), 404


# DELETE: Menghapus mahasiswa
@app.route("/mahasiswa/<int:id>", methods=["DELETE"])
def hapus_mahasiswa(id):
    for mhs in mahasiswa:
        if mhs["id"] == id:
            mahasiswa.remove(mhs)

            return jsonify({
                "pesan": "Mahasiswa berhasil dihapus"
            }), 200

    return jsonify({
        "pesan": "Mahasiswa tidak ditemukan"
    }), 404


# Menjalankan server (WAJIB DI BAGIAN PALING BAWAH)
if __name__ == "__main__":
    app.run(debug=True)
