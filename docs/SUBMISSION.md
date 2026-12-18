# Bukti Tugas CI/CD

## Latihan 1 - Pre-commit

Hook dipasang melalui `pre-commit install`. Pengujian lokal pada `test_main.py` menghasilkan `ruff-format ... Failed - files were modified by this hook`; Ruff Format memperbaiki spasi secara otomatis. Commit pertama ditolak dengan exit code 1. Setelah `git add test_main.py`, percobaan ulang lulus pada hook Ruff dan Ruff Format.

Commit hasil perbaikan: `83b6db1 test: verify pre-commit formatting`. Hook tidak dilewati.

## Latihan 2 - CI dan Pull Request

Workflow `.github/workflows/ci.yml` menjalankan job bernama `quality` untuk lint Ruff, pemeriksaan format Black, dan tes coverage. Pull request dengan check yang gagal tidak dapat digabung sampai diperbaiki.

## Latihan 3 dan Tugas Akhir - Coverage Gate

Tes menguji `tambah` dan `kurang`. Coverage gate minimum adalah 80 persen. Workflow menghasilkan `coverage.xml` dan menghentikan job jika ambang batas tidak tercapai.

Pull request tugas akhir: https://github.com/afrezz-ux/latihan-ci-cd/pull/1

- CI run pertama gagal karena assertion tes sengaja mengharapkan nilai penjumlahan yang salah: https://github.com/afrezz-ux/latihan-ci-cd/actions/runs/50196792186
- Setelah assertion diperbaiki, CI lulus: https://github.com/afrezz-ux/latihan-ci-cd/actions/runs/50197083372
- Kegagalan PR ini berasal dari tes, bukan dari format/lint. Hook lokal terpisah sudah membuktikan bahwa format tidak sesuai ditolak sebelum commit.
- Coverage gate diuji lokal dengan menambahkan fungsi tanpa test: coverage turun menjadi 50% dan pytest gagal dengan `Required test coverage of 80% not reached`. Fungsi uji sementara kemudian dihapus.
- Coverage yang terukur setelah perbaikan: 100%; threshold workflow: 80%.

## Branch Protection

Rule GitHub pada branch `main` sudah aktif:

- Pull request diwajibkan.
- Status check `quality` diwajibkan dan branch harus mutakhir.
- Enforcement untuk administrator aktif; force push dan penghapusan branch dinonaktifkan.
- Jumlah approval wajib disetel 0 agar pemilik repository pribadi dapat menggabungkan PR setelah semua check lulus.

## Codecov

Codecov bersifat opsional pada materi dan tidak diaktifkan karena memerlukan token rahasia dari akun Codecov. Coverage gate sudah dijalankan langsung oleh pytest dan GitHub Actions.

## Bukti yang Perlu Diambil

Screenshot harus diambil dari tampilan GitHub/terminal yang sebenarnya:

1. Percobaan commit yang gagal dan commit yang berhasil setelah perbaikan.
2. PR yang sempat gagal check, lalu lulus setelah perbaikan.
3. Actions run yang lulus dan menampilkan coverage.
4. Settings > Branches atau rule pada `main` yang menunjukkan PR dan status `quality` diwajibkan.

Belum ada screenshot PNG autentik di repository. Jangan menyebut transkrip teks atau gambar buatan sebagai screenshot asli; ambil tangkapan layar langsung dari terminal/GitHub jika dosen mewajibkannya.
