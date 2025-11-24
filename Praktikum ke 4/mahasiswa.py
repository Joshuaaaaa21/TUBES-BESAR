# Nama File: mahasiswa.py
# Pembuat : Joshua Briliant Suryana
# Tanggal: 6 Oktober 2025
# Deskripsi : Tipe bentukan Mahasiswa

# Definisi dan Spesifikasi Type
type TanggalLahir = tuple[int, int, int]
# type TanggalLahir : <tgl : int, bulan : int, tahun : int>
#   {<tgl, bulan, tahun> tgl adlaah tanggal kelahiran, bulan adalah bulan kelahiran, dan tahun adalah tahun kelahiran}
#   {tgl, bulan, tahun masing masing bernilai tgl > 0 <= 31, bulan > 0 < 12, tahun > 0}
type MataKuliah = tuple[str, str, int]
# type MataKuliah : <N : str, MK : str, n: int>
#   {<N, MK, n> N adalah NIM Mahasiswa, MK adalah Mata Kuliah, dan n adalah nilai mahasiswa dalam mata kuliah tersebut}
#   {n bernilai >= 0}
type Mahasiswa = tuple[str, str, TanggalLahir, MataKuliah ]
# type Mahasiswa : <N : str, nm : str, lahir : TanggalLahir, mk : MataKuliah>
#   {<N, nm, lahir, mk> N adalah NIM Mahasiswa, nm adalah Nama Mahasiswa, lahir adalah Tanggal Lahir Mahasiswa, dan mk adalah Mata Kuliah Mahasiswa}

# Definisi dan Spefisikasi Kontrukstor
# MakeTanggalLahir : int 
# Realisasi