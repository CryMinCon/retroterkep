# RetroTérkép – jogi dokumentumok véglegesítése

Állapot: 2026. december 6. **Második tervezet. Nem hatályos ÁSZF és nem végleges adatkezelési tájékoztató.** A felhasználó megerősítette, hogy az eladó és az adatkezelő a FEDAR TRANS Kft. Az alábbi nyitott kérdések közül ez a szerep tisztázott; a pontos cégadatok, a megőrzési rend és a szolgáltatók további ellenőrzése még szükséges. A korábbi Netlify-előnézet nem igazolja az űrlap kézbesítését vagy a szolgáltatói szerződések állapotát. Ez a módosítás GitHubra mentendő, új Netlify-telepítés nélkül.

## Elkészült fájlok

- `dist/adatkezeles.html`: a jelenlegi űrlaphoz és helyi látványtervezőhöz igazított adatkezelési tervezet.
- `dist/aszf.html`: egyedi reklámgrafikás térképek ajánlatadási, rendelési, jóváhagyási és teljesítési feltételei.
- `dist/assets/legal.css`: helyi betűkészleteket használó, mobilon olvasható és nyomtatható megjelenés.
- A főoldal láblécéből mindkét tervezet elérhető. Az ajánlatkérőből a részletes jogi szöveg új lapon nyílik, így a beírt mezők megmaradnak.
- A jelölőnégyzet a tájékoztatás megismeréséről szól, nem marketing-hozzájárulásról vagy ÁSZF-elfogadásról. Az űrlap továbbra is ajánlatkérő.
- Mindkét tervezet `noindex, follow` jelölésű; nincs felvéve a sitemapbe. A végleges szöveg teljes tartalmát szerződéskötés előtt megőrizhető formában is át kell adni.

## Üzemeltetővel tisztázandó tények

| Téma | Jelenlegi bizonyíték / nyitott kérdés | Véglegesítéshez szükséges lépés |
| --- | --- | --- |
| Eladó és adatkezelő | A felhasználó 2026. december 6-án megerősítette: FEDAR TRANS Kft.; nyilvános, nem hitelesített cégadat: FEDAR TRANS Szállítmányozási és Fuvarozási Kft., 6000 Kecskemét, Máriahegy tanya 41/D., 03-09-126888, 24752866-2-03. | Friss hivatalos cégadatok, cégbíróság és levelezési cím ellenőrzése. Az eladói/adatkezelői minőség megerősítve. A forrásból nem állapítható meg a képviseleti jogosultság. |
| Kapcsolat | Faragó Ernő, info@retroterkep.hu, +36 70 600 5790 szerepel az oldalon. | Panaszkezelési és adatvédelmi ügyintézés felelőse, elérhetőségek ellenőrzése. A kapcsolattartó nem automatikusan ügyvezető. |
| Vevőkör | Céges reklámajándék, kötelező cégnévmező. Fogyasztók kiszolgálása nincs megerősítve. | Csak vállalkozási célú rendelés vagy fogyasztói rendelés is? Utóbbinál a folyamatot és a szöveget is ehhez igazítani. Fogyasztói minőséget a tényleges jogviszony határoz meg. |
| Szerződés | Nincs webes kosár vagy fizetés. | Az írásos ajánlat → vevői rendelés → kifejezett eladói elfogadás rendjének elfogadása; teljes ÁSZF átadása; levelezési archiválás, verziók és visszakereshetőség rögzítése. |
| Ár és teljesítés | Egyedi ajánlat; 500-as közös gyártási minimum; nincs igazolt fix szállítási/fizetési feltétel. | Fizetési mód, előleg, határidő, fuvarozó vagy személyes átadás; grafikai munka díja és módosítási kerete. Ezek lehetnek ajánlatonként egyediek, de szerződés előtt teljesen meg kell állapodni bennük. |
| Elállás | A dokumentum személyre szabott térképre készült. | A kivétel konkrét termékre vonatkozó előzetes közlése. Nem egyedi készletáru vagy önálló grafikai szolgáltatás bevezetése külön tájékoztatást igényel. |
| Nyomda / könyvelés / szállítás | A forrásban nincs tényleges szolgáltató megnevezve. | Valós szolgáltatók, adatkörök, szerepek, szerződések/DPA-k tisztázása és a tájékoztató szükséges kiegészítése. |

## Adatkezelési működés – a szöveg önmagában nem végrehajtás

1. **Netlify-fiók és Forms:** a fiók szerződő személye, a hozzáférők, az értesítési címzett, a GDPR 28. cikk szerinti szerződés és az adattovábbítás garanciái ellenőrizendők. A forráskód megléte nem bizonyítja az értesítés kézbesítését vagy a fiókbeállításokat. Ez a feladat későbbi, külön fiókbeli ellenőrzést kíván; most nem történt Netlify-művelet.
2. **Levelezés:** a felhasználó által megadott kapcsolati cím `info@retroterkep.hu`. A levelezési szolgáltató és az esetleges továbbítás még nem ismert. A doménes cím alapján nem feltételezhető Gmail, Google Workspace vagy más szolgáltató. A valós konstrukcióhoz megfelelő szerződéses szerepet, szolgáltatóazonosítást és továbbítási garanciákat kell dokumentálni.
3. **Érdekmérlegelés:** céges kapcsolattartásnál és biztonsági naplózásnál dokumentálandó a konkrét jogos érdek, szükségesség, adatminimalizálás, érintetti elvárás, hatás és tiltakozás kezelése. A tervezet ennek elkészültét nem állítja.
4. **Megőrzési javaslat:** lezárt, megrendeléssé nem váló ügy 6 hónap; szerződés bizonyításához szükséges iratok az érintett igény esedékességétől általában 5 év; számviteli bizonylatok legalább 8 év; fogyasztói panasz 3 év. A határidők indokát, kezdetét, kivételeit és végrehajtását az üzemeltetővel rögzíteni kell. Ne tartsa meg automatikusan a teljes grafikai állományt és minden levelet a számlák kötelező idejéig.
5. **Törlési eljárás:** felelős és rendszeres felülvizsgálat kijelölése; törlés a Forms-felületen, értesítő levelekben, másolatokban és exportokban is. Szolgáltatói mentések és naplók kifutásának valós ideje még ismeretlen, ezért a dokumentumban sincs kitalált idő.
6. **Biztonság és joggyakorlás:** legszűkebb hozzáférési kör, erős azonosítás és fiókvédelem, incidensjelzési és érintetti kérelmeket kezelő eljárás. Ezek ellenőrzése nélkül nem állítható, hogy már működnek. Adatvédelmi tisztviselő kijelölési kötelezettségét a valós szervezet és tevékenység alapján kell megítélni.
7. **Valódi éles működés:** majdani publikáláskor a saját kódon túl a szolgáltató által hozzáadott elemeket, sütiket, hálózati kéréseket, a Forms-feldolgozást és az értesítési címzettet is külön ellenőrizni kell. Ilyen ellenőrzés most nem történt. Új analitika vagy marketingeszköz csak új adatkezelési felmérés és szükség szerint előzetes hozzájárulás mellett vezethető be.

## Véglegesítés menete

Az üzemeltetői válaszokat mindkét HTML-ben át kell vezetni; a feltételes vagy megerősítésre váró részeket a valós működés szerinti szövegre kell cserélni. A szerződéses folyamat és a fogyasztói tájékoztatás jogi felülvizsgálata indokolt. Csak ezután kapjon a dokumentum hatálybalépési napot és végleges verziójelzést, és kerüljön le a tervezetjelölés a lapokról, a főoldali hivatkozásokról és a modalból. Ez nem jogosít fel Netlify-publikálásra: továbbra is a felhasználó által kért GitHub-határ érvényes.

## Forrásaudit

Ellenőrzés napja: **2026. december 4.** Elsődleges jogszabályok és hivatalos szolgáltatói oldalak alapján. A külső cégadat-találat kizárólag ellenőrzendő azonosítási támpont, nem hivatalos cégkivonat.

- [GDPR magyar szövege – NAIH](https://www.naih.hu/files/CELEX_32016R0679_HU_TXT.pdf)
- [2001. évi CVIII. törvény – NJT](https://njt.jog.gov.hu/jogszabaly/2001-108-00-00), 4. §: szolgáltatói azonosítás és tárhelyadatok.
- [45/2014. (II. 26.) Korm. rendelet – NJT](https://njt.jog.gov.hu/jogszabaly/2014-45-20-22), különösen 11., 18., 20., 29. §; egyedi áru kivétele nem mentesít hibás teljesítésért.
- [373/2021. (VI. 30.) Korm. rendelet – NJT](https://njt.jog.gov.hu/jogszabaly/2021-373-20-22), különösen 11–15. §: fogyasztói áruhibák.
- [Ptk. – NJT](https://njt.jog.gov.hu/jogszabaly/2013-5-00-00); [az Országgyűlés jogtári közlése, VI. könyv](https://mkogy.jogtar.hu/jogszabaly?docid=a1300005.TV&pagenum=10), különösen 6:163. §.
- [Fogyasztóvédelmi törvény – NJT](https://njt.jog.gov.hu/jogszabaly/1997-155-00-00), 17/A. §: írásos panasz főszabály szerint 30 nap, panasz és válasz 3 éves megőrzése.
- [Számviteli törvény – NJT](https://njt.jog.gov.hu/jogszabaly/2000-100-00-00), 169. §; [NAIH-3659-2/2021. döntés](https://www.naih.hu/hatarozatok-vegzesek?download=407%3Aengedmenyezes-utani-koveteleskezelessel-kapcsolatos-adatkezeles-jogalapja-erintetti-kerelem-teljesitese) a legalább 8 éves bizonylati megőrzésről is.
- [NAIH elérhetőség](https://www.naih.hu/kozerdeku-adatok/1-szervezeti-szemelyzeti-adatok/1-1-kapcsolat-elerhetoseg): 1363 Budapest, Pf. 9.; az ügyfélszolgálati e-mailen eljárás nem kezdeményezhető.
- [Csongrád-Csanád Vármegyei Békéltető Testület](https://www.bekeltetes-csongrad.hu/), [kapcsolat](https://www.bekeltetes-csongrad.hu/kapcsolat/). A székhely szerinti regionális testület nem kizárólagos illetékességi kikötés.
- [Netlify DPA](https://www.netlify.com/pdf/netlify-dpa.pdf/) – megnyitott verzió: **2026. november 13.**, adatimportőr címe: **101 2nd Street, San Francisco, CA 94105**. Nem a korábbi dokumentumok eltérő címét vettük át. [Netlify Privacy Policy](https://www.netlify.com/privacy/).
- [Google Privacy Help Center](https://support.google.com/policies/answer/9581826?hl=en), „Enterprise customer requests & resources / Data processing through Google Cloud”: fogyasztói Gmail adatfeldolgozói szerepének kifejezett kizárása. [Google adatvédelmi irányelvek](https://policies.google.com/privacy?hl=hu).
- [Nem hitelesített cégadat-találat](https://creditonline.hu/hu/fedar-trans-kft/03091268881) – az itt látott cégadatokhoz üzemeltetői és hivatalos megerősítés szükséges; a cég aktuális jogi státuszáról a tervezet nem tesz állítást.

## Forrásból ellenőrzött technikai tények

- Az ajánlatkérő POST-kérésben URL-kódolt mezőket küld a Netlify Forms felé, nem tölti fel a látványtervező képeit. A sikeroldal csak megfelelő HTTP-válasz után nyílik meg.
- A designer helyi FileReader/canvas előnézetet készít; nincs saját fetch, süti vagy böngészőtárhely-mentés.
- A főoldal saját kódjában nincs analitikai/hirdetési tag; a betűkészletek helyiek. A szolgáltatói fiók és az éles válaszok vizsgálata nem történt meg.
- A 04-es logó rögzített, a logóválasztó már eltávolítva; az ajánlatkérő nem rendelési vagy fizetési felület. A valódi ajánlatár, fizetés, szállítás és vállalások egyedi megállapodást igényelnek.

## Ennek a módosításnak az ellenőrzése

- A `npm run build` és a három meglévő `npm test` teszt sikeres.
- A jogi oldalak magyar nyelve, egyedi azonosítói, tartalomjegyzékének céljai, tervezetjelölése, helyi hivatkozásai és követőkód nélküli önálló szerkezete ellenőrizve.
- A főoldali jogi változások előtti tartalom – beleértve a v7 animációt, a logókat, a galériát és a „Szolgáltatási terület” mezőt – az aktuális GitHub-verzióval egyezik.
- Böngészős látvány- és interakciós ellenőrzés nem fejeződött be: a helyi Chromium nem volt indítható, a cloud böngésző nem érte el a helyi előnézetet. Mobilmegjelenésre és popup/fókusz működésre nincs új vizuális igazolás.
- A commitüzenet `[skip netlify]` jelölése a kapcsolt automatikus telepítést kihagyja a [Netlify hivatalos leírása](https://docs.netlify.com/deploy/manage-deploys/manage-deploys-overview/) szerint. Ez nem tiltja le a fiókban a későbbi buildeket; a következő jelöletlen commit az addig összegyűlt módosításokat is tartalmazhatja.
