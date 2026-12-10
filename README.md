<h1 align="center">INAPYRA · Legal & Privasi</h1>

<p align="center">
  <img alt="GitHub Pages" src="https://img.shields.io/badge/GitHub%20Pages-online-222222?style=for-the-badge&logo=github&logoColor=white">
  <img alt="Aplikasi" src="https://img.shields.io/badge/Aplikasi-INAPYRA-3DDC84?style=for-the-badge&logo=android&logoColor=white">
  <img alt="Bahasa" src="https://img.shields.io/badge/Bahasa-ID%20%2F%20EN-0EA5E9?style=for-the-badge">
</p>

<p align="center"><b>Dokumen legal resmi untuk INAPYRA, sistem manajemen properti hotel dan akomodasi.</b><br>Halaman ini dipakai di Google Play Console, di dalam aplikasi, dan untuk transparansi kepada pengguna.</p>

<p align="center"><a href="https://yeriksinggalen.github.io/inapyra-legal/"><b>🌐 Buka situs: https://yeriksinggalen.github.io/inapyra-legal/</b></a></p>

---

## 📄 Halaman Publik

| Dokumen | Tautan |
|---|---|
| 🔒 Kebijakan Privasi (Privacy Policy) | [https://yeriksinggalen.github.io/inapyra-legal/privacy-policy.html](https://yeriksinggalen.github.io/inapyra-legal/privacy-policy.html) |
| 📜 Syarat & Ketentuan | [https://yeriksinggalen.github.io/inapyra-legal/terms-and-conditions.html](https://yeriksinggalen.github.io/inapyra-legal/terms-and-conditions.html) |
| 🗑️ Penghapusan Akun | [https://yeriksinggalen.github.io/inapyra-legal/account-deletion.html](https://yeriksinggalen.github.io/inapyra-legal/account-deletion.html) |
| 💬 Dukungan (Support) | [https://yeriksinggalen.github.io/inapyra-legal/support.html](https://yeriksinggalen.github.io/inapyra-legal/support.html) |
| 🏠 Beranda | [https://yeriksinggalen.github.io/inapyra-legal/](https://yeriksinggalen.github.io/inapyra-legal/) |

## 🧭 Cara Kerja

```mermaid
flowchart LR
    R["Repo ini<br/>(HTML/Markdown)"] -->|"push ke main"| GP["GitHub Pages"]
    GP --> W["Situs publik"]
    W --> PS["Google Play Console"]
    W --> APP["Menu Pengaturan di aplikasi"]
    W --> U["Pengguna"]
```

## 🛠️ Perawatan

- Ubah teks dokumen langsung di file halaman, lalu push ke branch `main`. GitHub Pages memperbarui situs otomatis.
- **Jangan** mengganti nama file atau nama repo: tautannya sudah dipakai di Play Console dan di dalam aplikasi.
- Perbarui tanggal berlaku setiap kali isi kebijakan berubah.

## 📝 Keterangan (English)

Public, bilingual legal and support pages for the INAPYRA Android application (`com.yerik.inapyra`), developed by Yerik Afrianto Singgalen.

### Published paths

- Home: https://yeriksinggalen.github.io/inapyra-legal/
- Privacy: https://yeriksinggalen.github.io/inapyra-legal/privacy-policy.html
- Terms: https://yeriksinggalen.github.io/inapyra-legal/terms-and-conditions.html
- Account deletion: https://yeriksinggalen.github.io/inapyra-legal/account-deletion.html
- Support: https://yeriksinggalen.github.io/inapyra-legal/support.html

GitHub Pages availability must be verified after publishing. For local preview, run `python3 -m http.server 8000` in this directory and open `http://localhost:8000/`. Run `python3 validate_site.py` for dependency-free structural/link/security checks.

The root contains five semantic HTML pages, one shared stylesheet under `assets/`, GitHub Pages support files, and the validation script. To revise legal text, update both Indonesian and English sections, all page metadata, document version, and effective date consistently. Keep descriptions aligned with what the Android app actually does; distinguish active processing from planned features.

Deploy from GitHub repository Settings → Pages → Build and deployment → Deploy from a branch → `main` → `/(root)` → Save.

These documents are a product-facing foundation, not a guarantee of legal compliance. Obtain professional legal review before broad commercial deployment or processing significant guest/payment information. Never commit credentials, guest data, internal URLs, or operational records.

---

<sub>© 2026 Yerik Afrianto Singgalen. Dokumen ini berlaku khusus untuk aplikasi INAPYRA.</sub>
