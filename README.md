# Hafalanku

## Pasang di GitHub Pages
1. Jalankan `python3 build.py`, lalu unggah repo ini.
2. GitHub: Settings > Pages > Deploy from a branch > `main` folder `/docs`.
3. Di HP, buka alamatnya lalu pilih "Tambahkan ke layar utama".

## Aktifkan simpan ke akun Google
1. Buka console.cloud.google.com, buat project, aktifkan **Google Drive API**.
2. Atur layar persetujuan OAuth (External), tambahkan scope `.../auth/drive.appdata`, lalu **Publish app**.
3. Buat Credentials > OAuth client ID > Web application.
   Authorized JavaScript origins: `https://NAMAUSER.github.io`
4. Tempel Client ID ke `GOOGLE_CLIENT_ID` di `index.html`, jalankan `python3 build.py`, unggah.

## Merilis fitur baru
Ubah `index.html`, naikkan `VERSION`, jalankan `python3 build.py`, unggah.
Pengguna tidak perlu instal ulang. Data mereka tetap ada.
