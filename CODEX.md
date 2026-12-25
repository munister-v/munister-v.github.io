# Codex — швидкий контекст

**Репо:** `munister-v/munister-v.github.io` → GitHub Pages → **https://munister.com**

| Що | Де |
|----|-----|
| Портфоліо | `/index.html` (+ `uk/`, `it/`, `fr/`, `de/`; it/fr/de збирає `scripts/build-i18n.py`) |
| CV | `/cv.html` + `Viacheslav-Munister-CV.pdf` (ATS-friendly, один стовпчик; `cv-ats.css`) |
| Застосунки | `/irpin/`, `/vidmar/`, `/architectura/`, `ampublishing.html` |
| Домен | `CNAME` → `munister.com` |

**PDF CV:** є 5 файлів: `Viacheslav-Munister-CV.pdf` (EN) і `-uk/-it/-fr/-de.pdf`; кнопка на кожній мовній версії веде на свій. Після змін у CV перегенерувати (для кожної мови з `/<lang>/cv.html`): `python3 -m http.server 8123` і `Chrome --headless=new --no-pdf-header-footer --print-to-pdf=Viacheslav-Munister-CV.pdf http://localhost:8123/cv.html`.

**Стилі першого екрана** головної вписані в `<style id="critical">`: після змін у `munister.css`, `theme.css`, шапці чи відкритті запустити `node scripts/build-critical.mjs` (Chrome, Node 22).

**Деплой:** `git push origin main` (статика, без білду).
