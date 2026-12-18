# Bukti Tugas CI/CD

## Latihan 1 - Pre-commit

Hook dipasang melalui `pre-commit install`. Percobaan commit atas kode yang tidak sesuai standar harus berakhir gagal; Ruff/Ruff Format memperbaiki sebagian perubahan. Stage ulang file yang diperbaiki dan ulangi dengan pesan `feat: add basic function`.

Hasil pengujian hook dicatat setelah percobaan dilakukan. Jangan gunakan `--no-verify`; tugas ini perlu membuktikan hook lokal benar-benar aktif.

## Latihan 2 - CI dan Pull Request

Workflow `.github/workflows/ci.yml` menjalankan job bernama `quality` untuk lint Ruff, pemeriksaan format Black, dan tes coverage. Pull request dengan format yang tidak benar harus memperlihatkan job gagal; setelah perbaikan di-push ke branch yang sama, job harus lulus.

## Latihan 3 dan Tugas Akhir - Coverage Gate

Tes menguji `tambah` dan `kurang`. Coverage gate minimum adalah 80 persen. Workflow menghasilkan `coverage.xml` dan menghentikan job jika ambang batas tidak tercapai.

## Bukti yang Perlu Diambil

Screenshot harus diambil dari tampilan GitHub/terminal yang sebenarnya:

1. Percobaan commit yang gagal dan commit yang berhasil setelah perbaikan.
2. PR yang sempat gagal lint/format, lalu lulus setelah perbaikan.
3. Actions run yang lulus dan menampilkan coverage.
4. Settings > Branches atau rule pada `main` yang menunjukkan PR dan status `quality` diwajibkan.

Jangan menyebut transkrip teks atau gambar buatan sebagai screenshot asli.
