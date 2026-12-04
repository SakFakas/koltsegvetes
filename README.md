# Költségvetés

Személyes költségvetés-követő webapp (PWA), metál dizájnnal.

- Havi kiadások és bevételek, kategóriák, 6 havi grafikon
- Rendszeres költségek (havi, negyedéves, féléves, éves)
- Állandó havi fizetés, a bevételből automatikus befektetési és megtakarítási rész jóváhagyással
- Megélhetési keret figyelmeztetéssel
- Biztonsági mentés és visszaállítás (.json)

**Az adatok csak a készüléken tárolódnak** (a böngésző helyi tárhelyén). Ez a repó csak az app kódját tartalmazza, személyes adatot nem.

Telepítés: nyisd meg a GitHub Pages címet a telefonon, majd „Hozzáadás a főképernyőhöz”.

## Kalóriaszámláló (`/kaloria/`)

Külön app ugyanebben a repóban: kalóriaszámláló kb. 470 ételes beépített magyar adatbázissal, étkezésenkénti naplóval, makrókkal, célkalória-kalkulátorral, saját ételekkel és biztonsági mentéssel. Az adatai szintén csak a készüléken tárolódnak.

## Részvényfigyelő (`/reszveny/`)

Részvény- és ETF-figyelő app: időtávos befektetési ötletek (3–5 hónap, 1–2 év, 3–5 év), heti hírösszefoglaló, 1 hét / 1 hónap / 6 hónap / 1 év / 5 év grafikonok, saját portfólió, ár-riasztások és osztaléknaptár. A portfólió és a riasztások csak a készüléken tárolódnak (biztonsági mentéssel). A `reszveny/data/` mappát ütemezett feladatok frissítik: az árfolyamokat minden reggel (Alpha Vantage), az ötleteket, a hírösszefoglalót és az osztalékokat szombatonként.
