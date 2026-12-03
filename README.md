# Zenei adatbázis

Kereshető CD- és dallista: **https://cluttermap.github.io/zene/**

- `db/zene-<verzió>.db.0` – SQLite adatbázis (egy fájlban; a `.0` végződés a könyvtár darabolt módja miatt kell): `dalok` (a 4 eredeti tábla gyűjteményenként rendezve), `eloadok` (előadó-lista), `gyujtemenyek` (id-tartományok), FTS5 indexek ékezetes és ékezet nélküli kereséshez
- `index.html` – keresőoldal; az [sql.js-httpvfs](https://github.com/phiresky/sql.js-httpvfs) segítségével a böngésző csak a szükséges részeket tölti le az adatbázisból (keresésenként kb. 50–300 KB).

Frissítéskor: `python3 build_db.py forras.db db/zene-<új verzió>.db.0`, töröld a régit, és az `index.html`-ben írd át a `DB_VERSION`-t és a `DB_LENGTH`-et (fájlméret bájtban). Darabolni nem szabad: a könyvtár nem kezeli a darabhatáron átnyúló olvasást.
