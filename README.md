# Menù — Antica Tradizione · Macelleria & Braceria

Menù digitale della **Macelleria & Braceria Antica Tradizione di Fuso Michele** (Cutrofiano).
Pagina singola, autonoma, stile elegante scuro (oro champagne su nero), tipografia
Cinzel + Cormorant Garamond, incisione guilloché, sigillo di ceralacca, dissolvenze
allo scroll e sezione recensioni Google.

## File

- `index.html` — il menù finale, **pronto all'uso** e autonomo (logo incorporato,
  animazioni e stili inclusi). I font Cinzel/Cormorant sono caricati da Google Fonts
  con fallback serif locali.
- `src/frame.html` — template grafico (stili + struttura + script effetti).
- `src/build_menu.py` — dati dei piatti + generatore: unisce `frame.html` e `logo.b64`
  e scrive `../index.html`.
- `src/logo.b64` — logo del ristorante come data URI (incorporato nella pagina).
- `src/menu_raw.txt` — estrazione grezza del menù originale (riferimento).

## Rigenerare il menù

Dopo aver modificato i piatti in `src/build_menu.py` o la grafica in `src/frame.html`:

```bash
cd menu/src
python3 build_menu.py   # riscrive menu/index.html
```

## Contatti nel menù

- Telefono / prenotazioni: **342 791 4923**
- Sito: https://www.anticatradizionemacelleria.it/
- Instagram: https://www.instagram.com/antica_tradizione_macelleria
- Facebook: https://www.facebook.com/anticatradizionemacelleria/
- TikTok: https://www.tiktok.com/@anticattadizionemaceller
- YouTube: https://youtube.com/@anticatradizionemacelleria

## Da completare

- **Indirizzo**: da confermare (dati online discordanti) e da inserire nel footer di `frame.html`.
- **Recensioni Google**: i pulsanti aprono la scheda Google della macelleria via ricerca
  Maps. Per un link diretto alla finestra "Scrivi una recensione" serve il *Place ID*
  della scheda Google Business.
