# Latihan CI/CD

Repository latihan Automasi CI/CD menggunakan Python 3.11, Ruff, Black, pytest, pytest-cov, dan pre-commit.

## Menjalankan Secara Lokal

Buat dan aktifkan virtual environment, lalu pasang dependency:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux/WSL:
source .venv/bin/activate
python -m pip install -r requirements.txt
pre-commit install
```

Jalankan pemeriksaan:

```bash
pre-commit run --all-files
ruff check .
black --check .
pytest --cov=main --cov-report=term-missing --cov-fail-under=80
```

Pre-commit menjalankan Ruff dan Ruff Format sebelum commit. Ruff dapat memperbaiki masalah yang aman secara otomatis; jika hook mengubah file, stage ulang perubahan dan ulangi commit.

## CI di GitHub Actions

Workflow `.github/workflows/ci.yml` berjalan pada push ke `main` dan setiap pull request ke `main`. Job `quality` memasang dependency pada Python 3.11, menjalankan Ruff, memastikan format Black benar, lalu menjalankan tes dengan laporan coverage XML.

Coverage minimum ditetapkan **80%** melalui `--cov-fail-under=80`. Jika lint, format, tes, atau threshold gagal, job `quality` menjadi gagal. Branch protection pada `main` mewajibkan pull request dan status `quality` berhasil sebelum merge.

## Contoh Kegagalan Hook

Untuk memverifikasi hook, perubahan Python yang tidak memenuhi lint/format dapat membuat percobaan commit gagal. Perbaiki file, stage ulang dengan `git add`, kemudian ulangi commit dengan Conventional Commit yang valid. Hook sengaja tidak dilewati.

## Status Layanan Opsional

Codecov tidak dipasang karena memerlukan token akun/repository dan bukan syarat utama. Coverage gate sudah dijalankan langsung oleh pytest di GitHub Actions.
