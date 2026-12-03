import sqlite3, sys, os, unicodedata

src, dst = sys.argv[1], sys.argv[2]
if os.path.exists(dst):
    os.remove(dst)
GY = ['csurka', 'sziszi', 'torony', 'torony2']


def sortkey(s):
    s = (s or '').upper()
    base = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
    return (base, s)


def num(x):
    try:
        return int(float(x))
    except Exception:
        return 10**9


s = sqlite3.connect(f'file:{src}?mode=ro', uri=True)
d = sqlite3.connect(dst)
d.execute('PRAGMA page_size=4096')
d.execute('PRAGMA journal_mode=DELETE')
d.execute('''CREATE TABLE dalok(id INTEGER PRIMARY KEY, gyujtemeny TEXT, cd_sorszam TEXT, track TEXT,
 eloado TEXT, cim TEXT, hossz TEXT, stilus TEXT, kiado TEXT, beerk TEXT, cd_cim TEXT, lej_dat TEXT, lej_ido TEXT)''')
d.execute('''CREATE TABLE eloadok(id INTEGER PRIMARY KEY, gyujtemeny TEXT, eloado TEXT, cd_db INTEGER, dal_db INTEGER)''')
d.execute('''CREATE TABLE gyujtemenyek(nev TEXT PRIMARY KEY, dal_min INTEGER, dal_max INTEGER,
 el_min INTEGER, el_max INTEGER, dal_db INTEGER, el_db INTEGER, cd_db INTEGER)''')

for g in GY:
    rows = []
    for r in s.execute(f'SELECT CD_SORSZAM,TRACK,ELOADO,SZAM_CIM,SZAM_HOSSZ,STILUS,KIADO,BEERK_DAT,CD_CIM,LEJ_DAT,LEJ_IDO FROM "{g}"'):
        r = [(x.strip() if isinstance(x, str) else x) for x in r]
        r = [None if x == '' else x for x in r]
        rows.append((g, *r))
    rows.sort(key=lambda r: (sortkey(r[3]), sortkey(r[9]), num(r[1]), num(r[2])))
    first = d.execute('SELECT coalesce(max(id),0)+1 FROM dalok').fetchone()[0]
    d.executemany('INSERT INTO dalok(gyujtemeny,cd_sorszam,track,eloado,cim,hossz,stilus,kiado,beerk,cd_cim,lej_dat,lej_ido) '
                  'VALUES (?,?,?,?,?,?,?,?,?,?,?,?)', rows)
    last = d.execute('SELECT max(id) FROM dalok').fetchone()[0]

    stats = {}
    for _, cd, _, el, *_ in rows:
        if not el:
            continue
        st = stats.setdefault(el, [set(), 0])
        st[0].add(cd)
        st[1] += 1
    efirst = d.execute('SELECT coalesce(max(id),0)+1 FROM eloadok').fetchone()[0]
    d.executemany('INSERT INTO eloadok(gyujtemeny,eloado,cd_db,dal_db) VALUES (?,?,?,?)',
                  [(g, el, len(v[0]), v[1]) for el, v in sorted(stats.items(), key=lambda kv: sortkey(kv[0]))])
    elast = d.execute('SELECT max(id) FROM eloadok').fetchone()[0]
    cds = len({r[1] for r in rows})
    d.execute('INSERT INTO gyujtemenyek VALUES (?,?,?,?,?,?,?,?)', (g, first, last, efirst, elast, len(rows), len(stats), cds))

d.execute('CREATE INDEX ix_cd ON dalok(gyujtemeny, cd_sorszam)')
d.execute('CREATE INDEX ix_el ON dalok(gyujtemeny, eloado)')
for name, rd in (('dalok_fts', 2), ('dalok_ek', 0)):
    d.execute(f"""CREATE VIRTUAL TABLE {name} USING fts5(cim, content='dalok', content_rowid='id',
     tokenize='unicode61 remove_diacritics {rd}', prefix='2 3')""")
    d.execute(f"INSERT INTO {name}(rowid,cim) SELECT id,cim FROM dalok")
    d.execute(f"INSERT INTO {name}({name}) VALUES('optimize')")
for name, rd in (('eloadok_fts', 2), ('eloadok_ek', 0)):
    d.execute(f"""CREATE VIRTUAL TABLE {name} USING fts5(eloado, content='eloadok', content_rowid='id',
     tokenize='unicode61 remove_diacritics {rd}', prefix='1 2 3')""")
    d.execute(f"INSERT INTO {name}(rowid,eloado) SELECT id,eloado FROM eloadok")
    d.execute(f"INSERT INTO {name}({name}) VALUES('optimize')")
d.commit()
d.execute('VACUUM')
print(d.execute('SELECT * FROM gyujtemenyek').fetchall())
