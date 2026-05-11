# Tugas Prinsip SOLID — Pemrograman Berorientasi Objek

## Anggota Kelompok

| No | Nama | NIM |
|----|------|-----|
| 1  | Muhammad Rayhan Setiawan | 2409106083 |
| 2  | Gilbert Finsen Zakaria Lian | 2409106110 |
| 3  | Riduan Ali | 2409106114 |
| 4  | Melchizedek Juliro Salomo Simangunsong | 2409106117 |


---

## Deskripsi Proyek

Proyek ini berisi **5 program Python** yang masing-masing menunjukkan:
- Versi **Non SOLID** — kode yang melanggar satu atau lebih prinsip SOLID
- Versi **SOLID** — kode yang telah direfactor sesuai prinsip SOLID

---

## Struktur Folder

```
solid_project/
│
├── README.md                        ← File ini
│
├── non_solid/
│   ├── 1_srp_non_solid.py           ← Melanggar SRP (Single Responsibility)
│   ├── 2_ocp_non_solid.py           ← Melanggar OCP (Open/Closed)
│   ├── 3_lsp_non_solid.py           ← Melanggar LSP (Liskov Substitution)
│   ├── 4_isp_non_solid.py           ← Melanggar ISP (Interface Segregation)
│   └── 5_dip_non_solid.py           ← Melanggar DIP (Dependency Inversion)
│
└── solid/
    ├── 1_srp_solid.py               ← Menerapkan SRP
    ├── 2_ocp_solid.py               ← Menerapkan OCP
    ├── 3_lsp_solid.py               ← Menerapkan LSP
    ├── 4_isp_solid.py               ← Menerapkan ISP
    └── 5_dip_solid.py               ← Menerapkan DIP
```

---

## Ringkasan Prinsip SOLID

| Prinsip | Kepanjangan | Inti |
|---------|-------------|------|
| **S** | Single Responsibility Principle | Satu class, satu tanggung jawab |
| **O** | Open/Closed Principle | Terbuka untuk ekstensi, tertutup untuk modifikasi |
| **L** | Liskov Substitution Principle | Subclass harus bisa menggantikan parent |
| **I** | Interface Segregation Principle | Interface kecil dan terfokus |
| **D** | Dependency Inversion Principle | Bergantung pada abstraksi, bukan konkret |

---

## Cara Menjalankan

```bash
# Jalankan versi Non SOLID
python non_solid/1_srp_non_solid.py

# Jalankan versi SOLID
python solid/1_srp_solid.py
```

> Membutuhkan Python 3.7 atau lebih baru.
