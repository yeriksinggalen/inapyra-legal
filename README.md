# INAPYRA Legal Website

Public, bilingual legal and support pages for the INAPYRA Android application (`com.yerik.inapyra`), developed by Yerik Afrianto Singgalen.

## Published paths

- Home: https://yeriksinggalen.github.io/inapyra-legal/
- Privacy: https://yeriksinggalen.github.io/inapyra-legal/privacy-policy.html
- Terms: https://yeriksinggalen.github.io/inapyra-legal/terms-and-conditions.html
- Account deletion: https://yeriksinggalen.github.io/inapyra-legal/account-deletion.html
- Support: https://yeriksinggalen.github.io/inapyra-legal/support.html

GitHub Pages availability must be verified after publishing. For local preview, run `python3 -m http.server 8000` in this directory and open `http://localhost:8000/`. Run `python3 validate_site.py` for dependency-free structural/link/security checks.

The root contains five semantic HTML pages, one shared stylesheet under `assets/`, GitHub Pages support files, and the validation script. To revise legal text, update both Indonesian and English sections, all page metadata, document version, and effective date consistently. Keep descriptions aligned with what the Android app actually does; distinguish active processing from planned features.

Deploy from GitHub repository Settings → Pages → Build and deployment → Deploy from a branch → `main` → `/(root)` → Save.

These documents are a product-facing foundation, not a guarantee of legal compliance. Obtain professional legal review before broad commercial deployment or processing significant guest/payment information. Never commit credentials, guest data, internal URLs, or operational records.
