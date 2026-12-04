# retrótérkép.hu

A retroterkep.hu statikus honlapjának forrása. A megjelenés és a szövegezés a jóváhagyott 03 – Pop és Poszt változatot követi. Márkanév és logó: **retrótérkép.hu**. A domain ékezet nélkül: **retroterkep.hu**.

## Ellenőrzés

Node.js 20 vagy újabb szükséges, külső csomagtelepítés nélkül.

```sh
npm run build
npm test
```

A weboldal a `dist/` könyvtárban található. A `scripts/check.mjs` a helyi hivatkozásokat, képeket, betűkészleteket, a jóváhagyott szöveget és az űrlap deklarációját ellenőrzi. A kalkulátor tesztje az eredeti ajánlat ársávhatárait és a bruttó összegeket vizsgálja.

## GitHub → Netlify

1. A Netlifyban importáld a `CryMinCon/retroterkep` repót, `main` ágról.
2. Build command: `node scripts/check.mjs`. Publish directory: `dist`. A `netlify.toml` tartalmazza ezeket.
3. A Forms résznél engedélyezd a form detection funkciót, majd indíts új deployt. A statikus HTML-ben deklarált űrlap neve `retroterkep-ajanlat`.
4. Az űrlapértesítés címzettjét a Netlifyban állítsd `faragoerno60@gmail.com` címre. Ez nem állítható be pusztán az oldalon szereplő e-mail-címmel.
5. A Netlify domainkezelésében add hozzá a `retroterkep.hu` és `www.retroterkep.hu` domaineket. Kizárólag a tényleges Netlify-projekt által visszaadott DNS-értékeket használd. A fő domain `retroterkep.hu`.
6. Ellenőrizd a HTTPS-t és az űrlap feldolgozását.

Az új kérések nem e-mailes hírlevél-feliratkozások. Az oldal nem tartalmaz látogatásmérő vagy hirdetési követőkódot, a betűkészletek helyben vannak. A cégnév-előnézet csak a böngészőben módosítja a mintát.

## Tartalom és élesítési állapot

- Eredeti térképkép: a rendelkezésre bocsátott termékismertetőből, képarányát megtartva.
- Korabeli reklámhátoldalak: nagyítható képgalériában. A korábbi PDF-letöltés eltávolítva.
- A bemutató hátoldali grafikák nem ügyfélreferenciák.
- Az egységárak és fizetési feltételek a jóváhagyott 03-as anyagban szereplő eredeti ajánlatból származnak.
- Az űrlaphoz hibaüzenet és e-mailes folytatás tartozik, a sikeroldalt csak sikeres kiszolgálói válasz után nyitja meg a JavaScript.
- A Netlify-projekt, form detection, értesítési cím, domain és DNS beállítása a tényleges fiókban szükséges; a forrás megléte nem igazolja az éles publikálást vagy az ajánlatkérés kézbesítését.
- A teljes cégazonosító és adatkezelési adatokhoz az üzemeltető megerősített adatai szükségesek; a forrás nem talál ki székhelyet, adószámot, cégjegyzékszámot vagy adatmegőrzési időt.

## Betűkészletek

Open Sans (400, 600, 800), valamint URW P052 Italic. A mellékelt fontlicencek az `dist/assets/fonts/` könyvtárban találhatók. A logó vektoros körvonalakat használ.

## Ellenőrzött működés – 2026. november 19.

- A buildellenőrzés és az ársávok három automatizált tesztje sikeres.
- Asztali előnézetben minden kép betöltött, oldalirányú túllógás nélkül.
- 345, 375 és 753 CSS-pixel szélességnél nem volt oldalirányú túllógás. A mobilmenü megnyílt.
- Az ajánlatkérő átvette a kiválasztott mennyiséget. A beágyazott adatkezelési ablak bezárása után az ajánlatkérő nyitva maradt, és a görgetés zárolása helyesen állt vissza.
- A cégnév-előnézet és a hátoldali minták váltása működött.
- Tényleges ajánlatkérés nem került elküldésre. Az éles Netlify-kézbesítés, e-mail-értesítés, domain és HTTPS még nincs igazolva.


## Nagyítós működési bemutató

A főoldal és a `/mukodes/` oldal ugyanazt a 34 másodperces MP4-et használja. A nagyító az eredeti réteges térkép részletét nagyítja, nem külön ráírt számokat. Egyetlen közös betétlap hordozza a kilenc eredeti kiinduló város nevét és az eredeti PDF teljes nyomtatott számsorait. Minden nyílásban látható az adat, a nagyítón kívül is. A nagyítóval kiemelt értékek: Budapest 85, Győr 208, Pécs 207, Szeged 86, Debrecen 192 km. Ezek a korabeli betétlap adatai.

Újrarenderelés: `python scripts/render-demo.py` (Pillow és ffmpeg szükséges). A `--stills` kapcsoló csak az ellenőrző képeket és a posztert készíti el. A forrás a `scripts/demo-assets/` mappában van. A régi videó közvetlen hivatkozásokhoz megmarad.

A nagyító mozgatása közben nincs célváros- és km-kiírás: az csak a megállás után jelenik meg. A szinkron ellenőrzése: `python scripts/demo.test.py`.

Pécs: Object 2106, Debrecen: Object 2023 – a városnevek bal oldalán lévő, kézzel ellenőrzött nyílások. A térbeli regresszióteszt a helyes ablakban látható és a régi helyen hiányzó számképet is ellenőrzi.

## Pop-art logók

A 9-es pop-art irány hat színváltozata maradt a honlapon, ékezetes „térkép” felirattal. A régi 39-es katalógus és képei eltávolítva. A színváltozatok `?logo=pop01` … `?logo=pop06` címmel megoszthatók; a korábbi vagy ismeretlen logóazonosítók az első pop-art változatra esnek vissza.

A betétlap előkészítése: `python scripts/prepare-insert.py "betétlap magyar ó.pdf"` (PyMuPDF, NumPy, SciPy, Pillow). A nyomtatott számok körvonalait raszterizáljuk és illesztjük; nincs OCR-alapú számbecslés. Az eredeti PDF SHA-256 azonosítója és a 232 ablakhoz tartozó forráskivágás az `insert-registration.json` fájlban szerepel, a változatlan számjegygrafikák az `insert-glyphs.webp` atlaszban. Ez az atlasz az illesztés ellenőrzéséhez marad meg; a v5 animáció a teljes eredeti számsorokat tartalmazó panelt használja.

A v5 bemutató a teljes betétlappanelt (`insert-panel.webp`, a PDF alsó bal paneljének kétszeres felbontású rasztere) mozgatja egyetlen rétegként. A rögzített előlap nyílásait csak az elmozdítás után alkalmazzuk. Így minden következő városnév és annak mind a 232 értéke áthalad a nyílásokon. A kilenc név ugyanazon a fizikai oszloptávolságon szerepel, a hosszú nevek a földgömb nyílásába vannak illesztve. A nyitó szakasz mind a kilenc oszlopnál megáll, majd Kecskemétre áll be a nagyítós leolvasáshoz. A záró szakaszban ismét együtt mozognak a nevek és a számok.

A v6 földgömbnyílása szabályos, párhuzamos oldalú, lekerekített sarkú téglalap, 72 fokban elfordítva és négyszeres felbontásból élsimítva. Az oldalsó listát az `insert-sidebar.json` eredeti, vizuálisan ellenőrzött 9 × 5 értéke vezérli. Minden beállított kiinduló városnál annak a nyomtatott oszlopát írjuk ki; a két oszlop közötti mozgás alatt nem rendelünk teljes értéksort egy kevert helyzethez. A Kecskeméthez tartozó nagyítós leolvasás ugyanezt az adatforrást használja.

A v7 térkép sárga oszlopában a csonkolt RETRO felirat helyén a teljes 04-es (rózsaszín–krém) logó szerepel. Az eredeti alcím és országfelirat a logó fölött marad, a teljes fejléc a sárga oszlopon belül van. A logó a földgömb és a nagyító útvonala alatt helyezkedik el, így egyik sem takarja. A változtatás az animált térkép rögzített előlapjának elrendezési eleme; az eredeti adatgrafika és a betétlap továbbra is változatlan forrásból készül.


## Adatkezelés és ÁSZF – 2026. december 4.

Elkészült a `/adatkezeles.html` és az `/aszf.html` részletes, nyomtatható **tervezete**, saját jogi oldali stílussal. Mindkettő a főoldal láblécéből elérhető; az ajánlatkérő rövid tájékoztatója a teljes adatkezelési szövegre mutat. A checkbox a tájékoztató megismerését rögzíti, nem marketing-hozzájárulást; az ajánlatkérés továbbra sem rendelés. A tervezetek `noindex` jelölésűek, nem szerepelnek a sitemapben.

A cégazonosítás, a vevőkör, a fizetési/átadási folyamat és a valós szolgáltatói adatkezelés megerősítése még szükséges. A megőrzési javaslat nem bizonyít beállított automatikus törlést. A véglegesítés konkrét kérdései és forrásai: [docs/legal/VEGLEGESITES.md](docs/legal/VEGLEGESITES.md). A dokumentumok addig nem tekinthetők hatályos, végleges szabályzatnak.

**A felhasználó kérése szerint a módosítás csak GitHubra kerül. Netlify-publikálás vagy fiókbeli módosítás nem történt.** A korábbi telepítési leírás nem felhatalmazás új deployra.

Forrásellenőrzés: a build és a három meglévő teszt sikeres; a két jogi oldal címei, azonosítói, belső hivatkozásai, helyi fájljai és tervezetjelzése ellenőrizve. A böngészős asztali/mobil látványellenőrzést a helyi előnézet elérési akadálya miatt nem lehetett befejezni. A GitHub-commit `[skip netlify]` jelölést kap a kapcsolt automatikus Netlify-build kihagyásához.
