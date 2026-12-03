# Zenei adatbázis

Kereshető CD- és dallista: **https://cluttermap.github.io/zene/**

- `db/zene.db.000…` – 10 MB-os darabokra vágott SQLite adatbázis (a 4 eredeti tábla – csurka, sziszi, torony, torony2 – egy `dalok` táblában, FTS5 teljes szöveges kereséssel)
- `index.html` – keresőoldal; az [sql.js-httpvfs](https://github.com/phiresky/sql.js-httpvfs) segítségével a böngésző csak a szükséges részeket tölti le az adatbázisból (keresésenként kb. 50–300 KB).

Frissítéskor: `split -b 10485760 -d -a 3 zene.db db/zene.db.`, az `index.html`-ben írd át a `databaseLengthBytes` értéket a fájlméretre, és növeld a `DB_VERSION`-t.
