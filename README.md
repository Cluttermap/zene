# Zenei adatbázis

Kereshető CD- és dallista: **https://cluttermap.github.io/zene/**

- `db/zene.db.000…` – 10 MB-os darabokra vágott SQLite adatbázis: `dalok` (a 4 eredeti tábla gyűjteményenként rendezve), `eloadok` (előadó-lista), `gyujtemenyek` (id-tartományok), FTS5 indexek ékezetes és ékezet nélküli kereséshez
- `index.html` – keresőoldal; az [sql.js-httpvfs](https://github.com/phiresky/sql.js-httpvfs) segítségével a böngésző csak a szükséges részeket tölti le az adatbázisból (keresésenként kb. 50–300 KB).

Frissítéskor: `split -b 10485760 -d -a 3 zene.db db/zene.db.`, az `index.html`-ben írd át a `DB_LENGTH` értéket a fájlméretre, és növeld a `DB_VERSION`-t.
