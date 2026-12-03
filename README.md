# Zenei adatbázis

Kereshető CD- és dallista: **https://cluttermap.github.io/zene/**

- `zene.db` – SQLite adatbázis (a 4 eredeti tábla – csurka, sziszi, torony, torony2 – egy `dalok` táblában, FTS5 teljes szöveges kereséssel)
- `index.html` – keresőoldal; az [sql.js-httpvfs](https://github.com/phiresky/sql.js-httpvfs) segítségével a böngésző csak a szükséges részeket tölti le az adatbázisból (keresésenként kb. 50–300 KB).

Frissítéskor cseréld le a `zene.db`-t, és az `index.html`-ben növeld a `DB_VERSION` értékét.
