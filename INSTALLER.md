# Installer `.exe`

Project ini bisa dibuat menjadi installer Windows biasa berbentuk `.exe` dengan:

- user dapat memilih folder instalasi
- file aplikasi diekstrak otomatis ke folder tersebut
- shortcut Start Menu dan Desktop opsional
- hasil runtime `output/` tidak ikut dibundel
- file `WhisperXIndonesia.zip` tidak ikut dibundel

## Tool yang dipakai

Skrip di repo ini memakai **Inno Setup 6**.

Unduh:

```text
https://jrsoftware.org/isinfo.php
```

## File yang ditambahkan

- `WhisperXIndonesia.spec`: konfigurasi build PyInstaller yang lebih ketat
- `build-exe.ps1`: helper rebuild `.exe`/folder `dist`
- `installer.iss`: definisi installer
- `build-installer.ps1`: helper build installer

## Rebuild aplikasi sebelum installer

Build lama terlihat memakai pendekatan yang terlalu agresif untuk `hidden import`, sehingga banyak submodul Python yang tidak dipakai ikut terbawa ke `dist`.

Untuk rebuild yang lebih ramping:

```powershell
.\build-exe.ps1
```

Jika Python/venv ada di lokasi lain:

```powershell
.\build-exe.ps1 -PythonExe "D:\WhisperX\.venv312\Scripts\python.exe"
```

Setelah `dist\WhisperXIndonesia` terbentuk ulang, baru build installer:

```powershell
.\build-installer.ps1
```

## Cara build

Pastikan folder berikut sudah ada:

```text
dist\WhisperXIndonesia
```

Lalu jalankan:

```powershell
.\build-installer.ps1
```

Jika `ISCC.exe` ada di lokasi lain:

```powershell
.\build-installer.ps1 -IsccPath "D:\Tools\Inno Setup 6\ISCC.exe"
```

Hasil installer akan dibuat di:

```text
installer-output\WhisperXIndonesia-Setup.exe
```

## Catatan ukuran

Installer `.exe` bisa lebih kecil daripada folder mentah karena memakai kompresi `lzma2`, tetapi:

- ukuran **setelah di-install** kurang lebih tetap besar
- sumber ukuran utama saat ini adalah DLL CUDA/Torch di `dist\WhisperXIndonesia\_internal\torch\lib`
- pengurangan ukuran dari sisi Python terutama datang dari build `.spec` baru yang tidak lagi membawa `collect-submodules` besar-besaran

Kalau targetnya benar-benar mengecilkan paket secara signifikan, opsi yang realistis adalah:

- buat build **CPU-only**
- sediakan varian terpisah: `CPU` dan `NVIDIA CUDA`
- audit paket PyInstaller agar modul yang tidak terpakai tidak ikut terbawa
