# Gemini CLI Saham Tech Advisor

Sebuah tools berbasis agen untuk Google Gemini CLI yang tugasnya menganalisis hubungan antara perkembangan developer open-source (dari GitHub) dengan nilai saham teknologi di pasar saham AS.

Jadi, daripada cuma ngandelin metrik finansial biasa kayak P/E ratio, agen ini melihat seberapa ramai developer pakai atau ngembangin suatu teknologi sebagai sinyal awal buat prediksi performa saham hardware dan teknologi.

## Cara Kerjanya

Project ini memanfaatkan framework custom `SKILL.md` dari Gemini CLI. Saat dikasih prompt, AI agent bakal otomatis jalanin script Python lokal buat ambil data API secara real-time, ngolah konteks teknisnya, lalu ngasih kesimpulan investasi dari sudut pandang engineering/teknologi.

- **Sumber Data:** API GitHub (jumlah stars/forks repo) & Yahoo Finance (harga saham AS real-time).
- **Eksekusi:** Jalan otomatis lewat custom tools di Gemini CLI.
- **Kegunaan:** Cocok buat mantau saham infrastruktur teknologi (misalnya NVDA, AMD, GOOGL) dibanding framework open-source yang ngedorong permintaannya (contohnya `llama.cpp`, `tensorflow`).

## 📂 Struktur Project

Semua logika agen disimpan rapi di folder tersembunyi `.gemini`, jadi bisa langsung kebaca otomatis sama Gemini CLI tanpa setup ribet.

```text
.
├── .gemini/
│   └── skills/
│       └── tech-correlator/
│           ├── scripts/
│           │   └── github_stock_sync.py  # Data fetching engine
│           └── SKILL.md                  # Agent instructions & routing
├── .gitignore
└── README.md
```
