# Radar IDX Syariah

Ganti app.py pada repositori Streamlit lama. File requirements.txt tetap sama. Untuk demo gunakan demo.json.gz tanpa ekstraksi tambahan. Pilih app.py sebagai entrypoint dan Python 3.12. Uji lokal dengan python -m pip install -r requirements.txt kemudian streamlit run app.py.

## Daftar saham

Acuan tetap DES OJK KEP-31/PM.01/2026, Lampiran I, periode II 2026. https://ojk.go.id/id/kanal/syariah/data-dan-statistik/daftar-efek-syariah/Pages/Daftar-Efek-Syariah-KEP31PM012026.aspx

634 kode kandidat dari nomor 1–635 kecuali BBMI. Aplikasi memeriksa simbol, jenis saham, bursa JKT, dan mata uang IDR dari Yahoo Finance. Ini bukan replikasi indeks ISSI. Saat terbit keputusan baru atau perubahan insidental, perbarui DEFAULT di awal app.py dan keterangan tanggal di sidebar. Jangan gunakan daftar lama untuk menyimpulkan status terkini.

Kosongkan daftar khusus untuk memindai semua kandidat atau masukkan beberapa kode dipisah spasi. Pemindaian dilakukan bertahap, enam permintaan paralel. Yahoo dapat membatasi akses atau terlambat. Periksa jumlah gagal dan waktu tiap harga. Data demo hanya mencakup 80 kode dari sampel lama. Data demo tidak dicampur dengan data online.

Filter awal Buy Potential dan Dalam Area. Kotak RRR dan RVOL tetap opsional. Gunakan Urutan tabel untuk mengurutkan hasil. Pada layar sempit tautan TradingView menggunakan ikon panah. CSV memuat hasil setelah filter. Gunakan untuk riset pribadi.
