# WhisperX Indonesia

GUI desktop sederhana untuk menjalankan transkripsi audio berbasis WhisperX dengan antarmuka Windows.

## Isi Repo

- `gui.py`: antarmuka aplikasi
- `transcriber.py`: proses transkripsi
- `WhisperXIndonesia.spec`: konfigurasi PyInstaller
- `build-exe.ps1`: script build aplikasi
- `installer.iss`: konfigurasi Inno Setup
- `build-installer.ps1`: script build installer

## Prasyarat

Sebelum menjalankan atau membuat installer, pastikan hal berikut tersedia:

- Windows
- Python 3.12
- virtual environment Python

Untuk build installer, tambahkan:

- `PyInstaller`
- `Inno Setup 6`

Unduh Inno Setup:

```text
https://jrsoftware.org/isinfo.php
```

## Menjalankan Project

Jika ingin menjalankan project dari awal di mesin baru:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python gui.py
```

Jika Anda memakai PowerShell dan aktivasi script diblokir, jalankan sementara:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Struktur Output Build

Setelah build, folder yang relevan adalah:

- `build/`: file kerja sementara PyInstaller
- `dist/WhisperXIndonesia/`: hasil aplikasi siap bundling
- `installer-output/`: hasil akhir installer `.exe`

## Cara Membuat Installer

### 1. Build aplikasi dengan PyInstaller

Jalankan:

```powershell
.\build-exe.ps1
```

Jika executable Python ada di lokasi lain:

```powershell
.\build-exe.ps1 -PythonExe "D:\WhisperXGUI\.venv312\Scripts\python.exe"
```

Hasil langkah ini akan masuk ke:

```text
dist\WhisperXIndonesia
```

### 2. Build installer dengan Inno Setup

Jalankan:

```powershell
.\build-installer.ps1
```

Jika `ISCC.exe` tidak ada di lokasi default:

```powershell
.\build-installer.ps1 -IsccPath "C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
```

Hasil installer akan dibuat di:

```text
installer-output\WhisperXIndonesia-Setup.exe
```

## Lisensi

Project ini menggunakan lisensi MIT. Lihat file `LICENSE`.
