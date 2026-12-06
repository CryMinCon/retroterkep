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

## Végleges logó

A jóváhagyott **04-es, rózsaszín–krém pop-art logó** rögzítve szerepel a főoldalon, a láblécben, a működési bemutató, a köszönő- és a hibaoldal fejlécében, valamint a böngészőikonként. A jogi tervezetek már ezt a változatot használták. A logóválasztó és a hozzá tartozó JavaScript/CSS eltávolítva. A régi `?logo=...` címek is a végleges 04-es megjelenést adják; nincs URL-paraméterrel választható arculat. A korábbi képfájlok archív forrásként a tárolóban maradnak.

A betétlap előkészítése: `python scripts/prepare-insert.py "betétlap magyar ó.pdf"` (PyMuPDF, NumPy, SciPy, Pillow). A nyomtatott számok körvonalait raszterizáljuk és illesztjük; nincs OCR-alapú számbecslés. Az eredeti PDF SHA-256 azonosítója és a 232 ablakhoz tartozó forráskivágás az `insert-registration.json` fájlban szerepel, a változatlan számjegygrafikák az `insert-glyphs.webp` atlaszban. Ez az atlasz az illesztés ellenőrzéséhez marad meg; a v5 animáció a teljes eredeti számsorokat tartalmazó panelt használja.

A v5 bemutató a teljes betétlappanelt (`insert-panel.webp`, a PDF alsó bal paneljének kétszeres felbontású rasztere) mozgatja egyetlen rétegként. A rögzített előlap nyílásait csak az elmozdítás után alkalmazzuk. Így minden következő városnév és annak mind a 232 értéke áthalad a nyílásokon. A kilenc név ugyanazon a fizikai oszloptávolságon szerepel, a hosszú nevek a földgömb nyílásába vannak illesztve. A nyitó szakasz mind a kilenc oszlopnál megáll, majd Kecskemétre áll be a nagyítós leolvasáshoz. A záró szakaszban ismét együtt mozognak a nevek és a számok.

A v6 földgömbnyílása szabályos, párhuzamos oldalú, lekerekített sarkú téglalap, 72 fokban elfordítva és négyszeres felbontásból élsimítva. Az oldalsó listát az `insert-sidebar.json` eredeti, vizuálisan ellenőrzött 9 × 5 értéke vezérli. Minden beállított kiinduló városnál annak a nyomtatott oszlopát írjuk ki; a két oszlop közötti mozgás alatt nem rendelünk teljes értéksort egy kevert helyzethez. A Kecskeméthez tartozó nagyítós leolvasás ugyanezt az adatforrást használja.

A v7 térkép sárga oszlopában a csonkolt RETRO felirat helyén a teljes 04-es (rózsaszín–krém) logó szerepel. Az eredeti alcím és országfelirat a logó fölött marad, a teljes fejléc a sárga oszlopon belül van. A logó a földgömb és a nagyító útvonala alatt helyezkedik el, így egyik sem takarja. A változtatás az animált térkép rögzített előlapjának elrendezési eleme; az eredeti adatgrafika és a betétlap továbbra is változatlan forrásból készül.


## Adatkezelés és ÁSZF – 2026. december 4.

Elkészült a `/adatkezeles.html` és az `/aszf.html` részletes, nyomtatható **tervezete**, saját jogi oldali stílussal. Mindkettő a főoldal láblécéből elérhető; az ajánlatkérő rövid tájékoztatója a teljes adatkezelési szövegre mutat. A checkbox a tájékoztató megismerését rögzíti, nem marketing-hozzájárulást; az ajánlatkérés továbbra sem rendelés. A tervezetek `noindex` jelölésűek, nem szerepelnek a sitemapben.

A cégazonosítás, a vevőkör, a fizetési/átadási folyamat és a valós szolgáltatói adatkezelés megerősítése még szükséges. A megőrzési javaslat nem bizonyít beállított automatikus törlést. A véglegesítés konkrét kérdései és forrásai: [docs/legal/VEGLEGESITES.md](docs/legal/VEGLEGESITES.md). A dokumentumok addig nem tekinthetők hatályos, végleges szabályzatnak.

**A felhasználó kérése szerint a módosítás csak GitHubra kerül. Netlify-publikálás vagy fiókbeli módosítás nem történt.** A korábbi telepítési leírás nem felhatalmazás új deployra.

Forrásellenőrzés: a build és a három meglévő teszt sikeres; a két jogi oldal címei, azonosítói, belső hivatkozásai, helyi fájljai és tervezetjelzése ellenőrizve. A böngészős asztali/mobil látványellenőrzést a helyi előnézet elérési akadálya miatt nem lehetett befejezni. A GitHub-commit `[skip netlify]` jelölést kap a kapcsolt automatikus Netlify-build kihagyásához.


## Technikai SEO-javítás – 2026. december 5.

- A köszönőoldal továbbra is `noindex` meta- és HTTP-fejlécet kap; a robots.txt már nem akadályozza a feltérképezését, így a kereső olvashatja a kizáró jelzést. A köszönőoldal és a jogi tervezetek nem szerepelnek a sitemapben.
- A `/mukodes/` oldal WebPage leírása egy VideoObject fő entitást tartalmaz. A név, leírás, poszter és MP4 a valódi bemutatóhoz kapcsolódik; a 34 másodperces hossz és az 1600 × 1200 felbontás a fájlból ellenőrzött. Nincsenek kitalált nézettségek, értékelések vagy céges hitelesítések.
- Az `uploadDate` és a videós sitemap `publication_date` értéke a v7 MP4 első, nyilvános forrásbeli feltöltésének időpontja: `2026-12-01T13:18:00Z`, commit: `95842a32245504dbdc4aafe4470aed4b97328960`. Ez az adott videófájl feltöltési előzménye, nem a saját domain vagy a Netlify telepítésének igazolása. Új videóverziónál a forrás, a poszter, a dátum és a leírás együtt frissítendő.
- A meglévő sitemap a bemutatóoldalhoz videós kiegészítést tartalmaz; a főoldal címe és H1-e változatlan. A látható történeti tartalom bővítését a következő szakasz részletezi. A bemutató megosztási metaadatai a videófájlra is mutatnak.
- A build az összes vizsgált HTML-oldalon ellenőrzi a JSON-LD olvashatóságát is. A Google általi elfogadás és a bővített megjelenés nem garantált.

Ez a módosítás csak GitHubra mentendő, `[skip netlify]` commitjelöléssel. Valós Netlify-telepítés, domain-/HTTP-vizsgálat, PageSpeed-mérés, Google Rich Results Test és Search Console-indexelés most nem történt. A feltérképezhetőség éles ellenőrzése és a sitemap Search Console-beli beküldése publikálás után szükséges. A technikai SEO-rész metaadatokat, robots.txt-t, sitemapet, dokumentációt és buildellenőrzést érint. A tartalmi bővítés új, a meglévő arculathoz illő történeti szakaszt ad a főoldalhoz.

Hivatalos háttér: [Google noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing), [VideoObject](https://developers.google.com/search/docs/appearance/structured-data/video), [videós sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps).


## Tartalmi bővítés – a térkép története, 2026. december 5.

A főoldal a bemutatkozás és a működési videó között önálló, nyitott történeti szakaszt kapott (`#tortenet`). A szöveg a papíralapú távolságkeresés élményéről, a csúszó betétlap működéséről, a rendelkezésre bocsátott archív reklámhátoldalakról és a mai céges felhasználásról szól. A három rövid előnykártya részletesebb lett, és két új GYIK-válasz tisztázza a korabeli adatok, illetve a saját arculat és az archív példák viszonyát.

A termék eredeti készítőjét, indulási évét, gyártástörténetét és a „Since 1990” felirat történeti alapját a felhasználó még nem erősítette meg. Ezeket a szöveg nem találja ki, és más kiadó távolságmutatójának történetét sem tulajdonítja ennek a terméknek. Az archív képek nem mai ügyfélajánlások. A konkrét eredettörténettel a szakasz később bővíthető.

A változtatás az eredeti arculathoz illő, külön `story.css` fájlt használ; nincs új kép, betűkészlet, külső beágyazás vagy követőkód. A történet teljes szövege a statikus HTML-ben szerepel, olvasásához és keresőbeli feldolgozásához nem kell JavaScript. A főoldal sitemap-dátuma a tényleges tartalmi bővítéshez igazodott.

Ellenőrzés: a build és a három meglévő teszt sikeres. A JSON-LD és a videós sitemap ugyanazt a forrásfájlt, posztert, időpontot és hosszt írja le; az XML feldolgozható, a helyi hivatkozások léteznek. A köszönőoldal megtartotta a `noindex` meta- és fejlécbeállítást.

Helyi böngészős önellenőrzés: asztali nézet (1363 pixel), valamint 390, 320 és 768 pixeles, ugyanazt az oldalt betöltő helyi iframe-nézetek. A belső dokumentumok mért tartalomszélessége 375/305/753 pixel volt, azonos scrollWidth mellett; az új történeti címsor sem lógott túl. A mobilmenü nyitása/zárása és az ajánlatkérő adatkezelési ablakából való visszatérés működött, a beírt név megmaradt. Valódi ajánlatkérést nem küldtünk. A nézetellenőrzés a helyi előnézetre vonatkozik; nem Netlify-deploy vagy éles sebességmérés. A korábbi jogi tervezetek asztali/mobil vizuális ellenőrzését ez nem helyettesíti.


## Végleges arculat és bemutatkozás – 2026. december 6.

- A 04-es logó minden érintett oldalon rögzített, a logóválasztó megszűnt. A logócsere statikus HTML-ben szerepel, JavaScript nélkül is érvényes.
- Új `#rolunk` szakasz és menüpont: a RetroTérkép célja, a többféle szolgáltatási területhez igazítható hátoldal, a látványtervező használata és a közvetlen ajánlatkérési folyamat. A kapcsolattartó továbbra is Faragó Ernő. Nem került be kitalált cégtörténet, alapítási év vagy ügyfélajánlás.
- A hátoldaltervező színminták szerint választható, nem szakmák szerint; a mező felirata továbbra is „Szolgáltatási terület”. A mintákban szereplő szövegek átírhatók.
- A december 5-i teljes történeti szöveg, a bővebb előnykártyák és GYIK, a SEO-metaadatok és a videós strukturált adatok megmaradnak. A saját domainre mutató canonical nem lett az előnézeti Netlify-címre cserélve.
- A jogi dokumentumok továbbra is tervezetek; a Netlify Forms tényleges beérkezése és értesítési címzettje nincs ezzel a módosítással igazolva.

A december 6-án korábban elkészült új Netlify-oldal az előző GitHub-verziót használja. **Ez a javítás csak GitHubra mentendő, `[skip netlify] [skip ci]` jelöléssel, új telepítés nélkül.** A korábbi, dátummal ellátott fejezetek történeti állapotleírások. Az új változat publikálásához később külön, tudatos telepítés szükséges.
