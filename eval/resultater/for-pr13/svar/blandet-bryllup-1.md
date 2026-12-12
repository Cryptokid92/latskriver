Rim: rim-bm

Arbeidslogg: rim-bm 2.8.0 (`--versjon` og `rim-bm sol` virker). `tekststudie.md`, `spilleliste.md` og `studier/` finnes ikke i arbeidsmappa. Jeg fant ingen utfylte lyttelogger i `tekster/`. Valg jeg har tatt: bokmål, form A (blandet) med rappede vers, sunget pre-refreng, refreng og bro, nittifem BPM. Vokalen er ikke angitt, så jeg har latt den stå åpen.

## Pass én — konsept

1. **Premiss:** Jeg-personen og en gammel bestekamerat har ikke snakket sammen på årevis. Bruden er en felles venn, og hun har satt dem ved samme bord. I vers én sitter de i middagen og småprater om renter og vær. I vers to er klokka to om natta, og de står i taxikøen. Der blir de ærlige, og jeg-personen tar et valg: nummeret på en serviett og felles taxi.
2. **Sjangerprofil:** blandet. Versene rappes, og pre-refrenget, refrenget og broen synges. Tempoet er nittifem BPM, som bestilt.
3. **Form A:** Verse 1 (8 bars) → Pre-Chorus (2) → Chorus (6) → Verse 2 (8 bars) → Chorus (6) → Bridge (4) → Chorus (6) → Outro (1). Det blir seksten verslinjer til sammen. Jeg anslår omtrent tre minutter, men det avhenger av arrangementet.
4. **Tittel og krok:** «Vi skåler for noen andre», valgt i krokverkstedet under.
5. **Adresse:** jeg til et bestemt du (vennen). Tanten og bruden er bare med som korte innslag.
6. **Kontrast:** før og nå (moped mot renter og vær) og offentlig og privat (skålen for brudeparet mot det de to ikke sier til hverandre).
7. **Flowplan:** `Verse 1: A=12 (bar 1–4), B=11 (bar 5–8) · Pre-Chorus: P=10 · Chorus: H (8/7) · Verse 2: A=12 (bar 1–4), B=11 (bar 5–8) · Bridge: C=8`
8. **Rimskjema:** Versene har AABBCCDD, med multirim eller innrim i hver firebarsblokk. Pre-refrenget har AA, refrenget AABBAA og broen ABCB.
9. **Rimord til «andre»:** Disse er slått opp i rim-bm. `andre --vanlige` ga «klandre» og «vandre». `--par` ga treff med multirim på «hverandre» og «forandre». «Hverandre» bærer rimparet i kroken.

Favorittsjekk: Kroken er en handling som peker på et valg. Vers én har et sted (bryllupsmiddagen), gjenstander (bordkort, lånt dress, smør og salt) og handlinger. Vers to flytter tid og sted til taxikøen klokka to og ender med et valg. Versene er rappet med 11–12 stavelser per linje, mens refrenget synges med 7–8.

## Krokverksted

Alle kandidatene er sjekket i én kjøring med `rim-bm --krok`:

```text
 8  Vi skåler for noen andre             «andre» · multi · 7 rene rim (2 vanlige)
 8  Hun sa ja, vi sa ingenting           «enting» · multi · 22 rene rim (3 vanlige)
 8  Hvem satte oss ved samme bord?       «or» · 1342 rene rim (176 vanlige)
 8  Bord nummer sju, to tomme glass      «ass» · 420 rene rim (46 vanlige)
 9  Klokka ett, og du er her ennå        «å» · 455 rene rim (102 vanlige)
10  Gi meg en dans før de slår av lyset  «yset» · multi · 8 rene rim (0 vanlige) · utenfor fem–ni stavelser
 9  Det var livet som skilte oss ad      «ad» · 504 rene rim (32 vanlige)
 9  Si noe før talen er ferdig           «erdig» · multi · 71 rene rim (15 vanlige)
 8  Du har fortsatt samme latter         «atter» · multi · 351 rene rim (22 vanlige)
 8  Ta av deg slipset, bli igjen         «enn» · 670 rene rim (60 vanlige)
 8  Bordkortet visste mer enn oss        «åss» · 37 rene rim (13 vanlige)
 8  Ti år på ett glass champagne         «agne» · multi · 16 rene rim (3 vanlige)
 9  Lenge siden, sa du, og jeg lo        «o» · 879 rene rim (190 vanlige)
```

Ingen av kandidatene er brukt før eller står på klisjélista. Jeg strøk «Gi meg en dans …» fordi den har ti stavelser og ender på en uvanlig rimlyd. «Bord nummer sju …» og «Du har fortsatt samme latter» strøk jeg fordi de bare er stemning.

- **Valgt:** «Vi skåler for noen andre». Linja er en handling med en vri: de skåler for brudeparet, men ikke for vennskapet sitt. «Hverandre» gir et multirim som fullfører tanken. Kroken har åtte stavelser og åpen a-vokal i «andre».
- **Reserve 1:** «Hvem satte oss ved samme bord?» Den har mange rim, men spørsmålet blir stående fast i middagen. Bildet passet bedre i broen.
- **Reserve 2:** «Hun sa ja, vi sa ingenting» Den tapte fordi verktøyet legger trykket på andre stavelse i «ingenting». Det gjør rimet usikkert, og linja handler mer om brudeparet enn om de to vennene.

## Pass to — pre-refreng og refreng

```text
[Pre-Chorus]
Talen er ferdig, alle reiser seg      (10)
du løfter glasset ditt og ser på meg  (10)

[Chorus]
Vi skåler for noen andre              (8)
og ikke for hverandre                 (7)
Glassene klirrer i takt               (7)
over alt som aldri ble sagt           (8)
Vi skåler for noen andre              (8)
og ikke for hverandre                 (7)
```

## Pass tre — ferdig tekst

```text
[Verse 1]
Bruden har satt bordkortet mitt rett inntil ditt
og dressen din sitter, mens min er lånt og slitt
Sist vi satt så nær, var det bak på mopeden
nå snakker vi renter og været isteden
Du sender smør og salt uten at jeg spør
og du ler med hele kroppen, sånn som før
Ei tante ved bordet tror vi er et par
Du svarer «brødre», og jeg legger til «var»

[Pre-Chorus]
Talen er ferdig, alle reiser seg
du løfter glasset ditt og ser på meg

[Chorus]
Vi skåler for noen andre
og ikke for hverandre
Glassene klirrer i takt
over alt som aldri ble sagt
Vi skåler for noen andre
og ikke for hverandre

[Verse 2]
Klokka to, og vi står og fryser i køen
og vinden kommer salt og kald inn fra sjøen
Du skrev meg meldinger, men trykket aldri send
jeg har like mange, og begge ler igjen
Jeg skriver nummeret på en serviett
og du bretter den lett og holder den tett
Vi deler taxi, du skal en annen vei
og du sovner med hodet ditt tungt mot meg

[Chorus]
Vi skåler for noen andre
og ikke for hverandre
Glassene klirrer i takt
over alt som aldri ble sagt
Vi skåler for noen andre
og ikke for hverandre

[Bridge]
Bruden visste hva hun gjorde
da hun satte meg ved ditt bord
Hun blunket fra dansegulvet
og hun sa det uten et ord

[Chorus]
Vi skåler for noen andre
og ikke for hverandre
Glassene klirrer i takt
over alt som aldri ble sagt
Vi skåler for noen andre
og ikke for hverandre

[Outro]
Neste gang skåler vi for hverandre
```

**Stavelser:**
- Verse 1: A=12: 12 12 12 12 · B=11: 11 11 11 11
- Pre-Chorus: P=10: 10 10
- Chorus: H: 8 7 7 8 8 7 (likt i alle tre)
- Verse 2: A=12: 12 12 12 12 · B=11: 11 11 11 11
- Bridge: C=8: 8 8 8 8
- Outro: 10

Det er ingen ad-libs. `rim-bm --tekst --sjekk` med både `--profil rap` og `--profil sang` på kontrollkopien med flowmerker ga «ingen funn».

**Rimlogg** (alle parene er slått opp med `rim-bm --par` eller `--tekst`):
- I kroken: «andre / hverandre» er multirim, og «takt / sagt» er et lydrim med lyden «sakt».
- I pre-refrenget og vers to: «seg / meg» og «vei / meg» er lydrim.
- I vers én: «ditt / slitt» rimer, «mopeden / isteden» er multirim, og «spør / før» har innrim på «smør». «par / var» rimer også.
- I vers to: «køen / sjøen» er multirim, «send / igjen» er et lydrim med lyden «senn», og «serviett / tett» har innrim på «lett».
- I broen: «bord / ord» rimer. «gjorde / bord» er bare assonans på 80 % (middels) og er ikke tellende, fordi linjene 1 og 3 i broen er urimet etter ABCB-skjemaet.

**Uttale:**
- «noen» skal ha to stavelser (no-en). Hvis den blir dratt sammen til «non», mister kroken en stavelse.
- «hverandre» har stum h og skal uttales «verandre».
- «bordkortet» har stum d og uttales «bo:rkortet».
- «gjorde» uttales «jore», med stum d.
- I «sjøen» må sj-lyden komme tydelig fram.

**Svakest:** Vers to, linje seks («og du bretter den lett og holder den tett»). «Lett» står der mest for å gi innrim. Et mulig kutt er «du bretter den i fire og holder den tett» (12). Den er mer konkret, men har én stavelse for mye for B=11 og må justeres. Alternativt kan innrimet hentes et annet sted i blokka.

---

## Lyttelogg

Fylles bare etter faktisk lytting i Suno. Én blokk per versjon du har hørt hele.
Bytt én ting mellom versjonene, tekst, stil eller ett seksjonsmerke, og skriv hva som flyttet seg.
Første versjon har rene seksjonsmerker som [Verse 1] og [Chorus].

**Oppsett:** stil: … · exclude: … · voice/persona: … · max mode: … · audio influence: …

### V1 · ÅÅÅÅ-MM-DD · karakter …/5

- **Krok sitter:** ja / nei. …
- **Behold:** …
- **Uttale:** «ord» ble sunget som «…» → tiltak: egne-ord / uttale.txt / lydstaving
- **Flow:** [seksjon] linje … …
- **Merker:** rene i V1 / endret siden forrige versjon: …
- **Neste:** én endring til V2

### Lærdom

- [ ] Uttalefeil lagt inn i `dicts/egne-ord.txt` eller `dicts/uttale.txt`
- [ ] Endring i Låtskriver.md eller profilen: …

**Status:** klar for Suno · lyttet · fornøyd (flytt til `fornoyd/` når brukeren sier det) · forkastet
**Beste versjon:** V…
