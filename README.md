# Radar IDX untuk Streamlit Community Cloud

1. Buat repositori GitHub pribadi. Unggah app.py dan requirements.txt di direktori utama. Sertakan demo.json.gz tanpa mengekstraknya untuk mengaktifkan demo lokal 23 Desember 2026.
2. Buka https://share.streamlit.io dan pilih Create app. Hubungkan repositori, pilih branch yang digunakan, lalu isi Main file path dengan app.py. Pilih Python 3.12 di Advanced settings jika tersedia.
3. Klik Deploy. Gunakan pengaturan akses privat untuk riset pribadi. Tidak ada API key atau database yang perlu diisi.

## Uji lokal

    python -m pip install -r requirements.txt
    python -m streamlit run app.py

## Penggunaan

Data diminta saat sesi dibuka dan saat memilih Pindai / perbarui. Hasil permintaan identik dapat tersimpan 30 detik. Filter memakai hasil terakhir sampai Anda memindai lagi. Tidak ada streaming tick. Waktu harga menggunakan WIB. Sumber Yahoo Finance dapat terlambat, membatasi alamat server bersama atau mengubah endpoint. Jika muncul HTTP 429, tunggu dan coba daftar lebih kecil seperti ASII BBCA ENRG. Jika diblokir, pilih demo untuk pengujian. Demo tidak menggantikan data online secara otomatis.

Daftar awal 119 saham pilihan, dapat diubah hingga 150 per pemindaian. Acuan sinyal mengikuti mode Confirmed + Potential dari skrip AGAIG v3.8.1 NPR. Filter, simulasi dan batasan dijelaskan di dalam aplikasi. Periksa hak penggunaan data dan indikator sebelum publikasi.
