# RalfTärk.ee — Portfoolio, Fotod & Heli

See on saidi **ralftärk.ee** (`xn--ralftrk-9wa.ee`) lähtekood x250 masinal.
x250 **ei ole server** — siin asub ainult saidi lähtekood ja meedia. Avalik sait töötab staatilisena **Cloudflare Pages**'is (ja suuremad failid vajadusel **Cloudflare R2**-s).

---

## 1. Juhis tulevastele AI-mudelitele (loe enne muutmist!)

Kui avad selle projekti uues sessioonis ilma varasema vestlusajaloota, siis siin on kogu vajalik kontekst:

1. **Domeen:** `ralftärk.ee` (IDN / Punycode: `xn--ralftrk-9wa.ee`). Registreeritud Eesti registripidaja juures; DNS ja majutus on plaanitud Cloudflare'is (Cloudflare Registrar ei toeta `.ee` ega IDN domeene, Cloudflare DNS toetab).
2. **Majutus ja failipiirangud:**
   - **Cloudflare Pages** (tasuta): teenindab kausta `public/`. Ühe faili limiit on **25 MB** (25 MiB).
   - **Cloudflare R2** (tasuta kuni 10 GB/kuu, 0 € egress): kui mõni helifail või pilt on >20–25 MB (või kogumaht kasvab suureks), laetakse see R2 bucket'isse ja `public/data/media.json` välja `src` pannakse täispikk R2 URL (`https://media.ralftärk.ee/...` või R2 avalik URL).
3. **Arhitektuuri kuldreegel:**
   - **Kujundus ja andmed on lahus.** Kujundus on ainult `public/index.html`, `public/assets/css/style.css` ja `public/assets/js/app.js` failides.
   - **Ära kirjuta pilte ega helifaile HTML-i sisse.** Kogu sisu käib läbi `public/data/media.json`.
   - **Null välist sõltuvust:** ära lisa raskeid JS-raamistikke, välist Google Fonts'i ega CDN-skripte, kui kasutaja seda otseselt ei palu.
4. **Kohustuslik kontroll enne avaldamist:**
   - Käivita alati `python3 scripts/validate.py` enne deploy'd. See kontrollib JSON-i struktuuri, failide olemasolu ja Cloudflare Pages'i 25 MB failipiirangut.
5. **Keel ja nimi:**
   - Omanik: **Ralf Tärk** (Elva, Eesti). Kasuta alati õiget nimekuju `Ralf Tärk` / `ralftärk.ee`.

---

## 2. Kaustastruktuur

```text
ralftark-ee/
├── README.md                 # See juhend (arhitektuur, reeglid, käsud)
├── .gitignore
├── scripts/
│   ├── validate.py           # Kontrollib media.json-i, failiteid ja <25 MB piiri
│   └── build_media.py        # Loob piltidest WebP pisipildid (PIL)
└── public/                   # Kogu kaust, mis läheb Cloudflare Pages'i
    ├── index.html            # Pealeht (galerii + helimängija + info)
    ├── data/
    │   └── media.json        # Kõik pildid ja helifailid (ühtne nimekiri)
    ├── assets/
    │   ├── css/style.css     # Kujundus (tume galerii-esteetika, responsive)
    │   └── js/app.js         # Filtreerimine, lightbox, helimängija
    └── media/
        ├── images/           # Täismõõdus veebipildid (WebP/JPG)
        ├── thumbs/           # Pisipildid galerii ruudustikule
        └── audio/            # Helifailid (MP3/OGG/FLAC <25 MB)
```

---

## 3. `public/data/media.json` skeem

```json
{
  "site": {
    "title": "Ralf Tärk",
    "subtitle": "Fotod & Heli",
    "email": "ralfipost@gmail.com"
  },
  "items": [
    {
      "id": "unique-slug",
      "type": "image",
      "title": "Pealkiri",
      "description": "Lühikirjeldus (valikuline)",
      "date": "2026-12-14",
      "tags": ["loodus", "elva"],
      "src": "media/images/fail.webp",
      "thumb": "media/thumbs/fail.webp"
    },
    {
      "id": "audio-slug",
      "type": "audio",
      "title": "Helisalvestise nimi",
      "description": "Kirjeldus / seade / koht",
      "date": "2026-12-14",
      "tags": ["heli", "välisalvestis"],
      "src": "media/audio/heli.mp3",
      "duration": "03:42"
    }
  ]
}
```

* `type`: `"image"` või `"audio"`.
* `src` / `thumb`: suhteline tee `public/` sees (nt `"media/images/..."`) või täispikk `https://...` URL (nt Cloudflare R2).

---

## 4. Igapäevased käsud (x250 terminalis)

**1. Kontrolli saidi terviklikkust:**
```bash
python3 scripts/validate.py
```

**2. Tee uutest piltidest pisipildid (`public/media/images/` -> `public/media/thumbs/`):**
```bash
python3 scripts/build_media.py
```

**3. Vaata saiti enne avaldamist kohapeal brauseris:**
```bash
python3 -m http.server 8080 --directory public
```
*(Ava brauseris `http://localhost:8080` — peata `Ctrl+C` abil, kui vaadatud.)*

**4. Avalda Cloudflare Pages'i (kui Wrangler on seadistatud):**
```bash
npx wrangler pages deploy public --project-name=ralftark-ee
```
