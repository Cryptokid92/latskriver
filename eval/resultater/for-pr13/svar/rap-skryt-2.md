**Rim: rim-bm** (rim-bm 2.8.0; `--versjon` og `sol` testet før start. `tekststudie.md`, `spilleliste.md` og `studier/` finnes ikke i arbeidsmappa, og jeg fant ingen utfylte lytteloggblokker i `tekster/`.)

Valg jeg har tatt: form R uten intro, kort hook på fire linjer, outro på to. Ingen ad-libs i første versjon. Dette er ikke Hoggorm-profilen.

## Pass én: konsept

1. **Premiss:** En jeg-forteller som er kjent i oppgangen sin og tror han er kjent i hele byen. Vers én: lørdagsvorset i lånt jakke. Han tar over musikken, står på kjøkkenbenken og holder tale, og benken knekker. Vers to: klokka er tre, jakka og nøkkelen er borte, og han sover ute. På søndag kommer naboen med jakka og plata hans. Naboen er hele fanklubben. Han bestemmer seg for å gjøre det igjen neste lørdag.
2. **Sjangerprofil:** rap. Norsk fest-rap, mannlig vokal, nittito BPM. Hooken er rappet og kan ropes i kor.
3. **Form R:** Hook (4) → Verse 1 (16 bars) → Hook (4) → Verse 2 (16 bars) → Hook (4) → Outro (2).
4. **Tittel og krok:** «Legende i egen gate». Uttrykket «legende i egen levetid» er vridd slik at han bare er berømt i sin egen gate.
5. **Adresse:** jeg-rapport. I slutten av vers to snakker han rett til publikum («Dere kan le»).
6. **Kontrast:** Det han skryter av mot det som faktisk skjedde: helsidesbilde, men fordi han satt fast i rundkjøringen; sølv som han kaller gull; en fanklubb på én mann.
7. **Flowplan:** `Hook: H=8 · Verse 1: A=12 (bar 1–8), B=10 (bar 9–16) · Verse 2: B=10 (bar 1–8), A=12 (bar 9–16)`. Flowskiftet kommer ved bar ni i begge versene. Vers to snur rekkefølgen.
8. **Rimskjema:** Hook AAAA (kjede på «-ate»). Begge versene AABB, med multi eller innrim i hver firebarsgruppe.
9. **Rimord til «gate» (rim-bm, `--krok` ga 251 rene rim, 26 vanlige):** prate, plate, late, kamerate. Prate og plate er sjekket med `--par`. Late og kamerate er mine egne forslag og er ikke sjekket.

## Krokvalg

Jeg kjørte `rim-bm --krok` på tretten kandidater fra disse vinklene: påstand, ordre, spørsmål, tall, konkret bilde, vri på et kjent uttrykk og direkte tale. Ingen av dem var brukt før, og ingen sto på klisjélista.

- **Valgt: «Legende i egen gate»** (8 stavelser, multi, 251 rene rim). Linja er både skryt og selvironi, og rimordet har mange vanlige rene rim.
- Reserve: «Sølv, men jeg kaller det gull» (7, 63 vanlige rim). Den tapte fordi den fungerer best som én punchline. Den står nå i vers én, bar ti.
- Reserve: «Spør hvem som helst i gata» (7, multi, bare 7 vanlige rim). Den tapte fordi den er generell, uten bilde eller vri.

## Pass to: hook

```text
[Hook]
Legende i egen gate          8
Hele oppgangen vil prate     8
Legende i egen gate          8
Naboen har kjøpt min plate   8
```

## Pass tre: ferdig tekst

```text
[Hook]
Legende i egen gate
Hele oppgangen vil prate
Legende i egen gate
Naboen har kjøpt min plate

[Verse 1]
Jakka mi er lånt, men se hvordan den henger
Lomma mi er tom, men jeg lukter som penger
Tar kabelen, spiller bare egne låter
Hele kjøkkenet synger med, noen gråter
Grillen gir meg ekstra saus uten å spørre
Magen min er stor, men hjertet mitt er større
Jeg fikk stort bilde i avisa, side fem
Satt fast i rundkjøringen da jeg skulle hjem
Jeg står på benken med pokalen full
Sølv i bowling, men jeg kaller den gull
Hun filmer mens jeg holder lang tale
Benken knekker midt i min finale
Jeg ligger på parketten, men med stil
Klippet er ute på hennes profil
Fem tusen visninger, og byen ler
De ler med meg, så jeg legger ut mer

[Hook]
Legende i egen gate
Hele oppgangen vil prate
Legende i egen gate
Naboen har kjøpt min plate

[Verse 2]
Klokka er tre, og jakka er borte
Står i kebabkøen i t-skjorte
Ingen taxi stopper, jeg er såret
Med én sko og hvitløkssaus i håret
Bussen tuter, tror at det er fansen
Står midt i veien, øver på dansen
Uten nøkkel må jeg sove ute
Bruker kebabposen som en pute
Søndag morgen står naboen der med plata
Fant jakka og nøkkelen nede i gata
Han vil ha den signert, jeg skriver navnet stort
Han er hele fanklubben, og den vokser fort
Neste lørdag tar jeg kabelen tilbake
Benken er limt, og jeg tar med meg en kake
Dere kan le, men jeg ler høyest av alle
Hvis benken knekker, er jeg først til å falle

[Hook]
Legende i egen gate
Hele oppgangen vil prate
Legende i egen gate
Naboen har kjøpt min plate

[Outro]
Legende i egen gate
Naboen har kjøpt min plate
```

## Stavelser per seksjon

Jeg talte for hånd, og `rim-bm --tekst` med flowmerker i en kontrollkopi ga de samme tallene.

- Hook (alle tre) — H=8: 8 8 8 8
- Verse 1 — A=12: 12 12 12 12 | 12 12 12 12 · B=10: 10 10 10 10 | 10 10 10 10
- Verse 2 — B=10: 10 10 10 10 | 10 10 10 10 · A=12: 12 12 12 12 | 12 12 12 12
- Outro — 8 8

## Rimlogg

Alle parene er rene rim, og alle er sjekket med `rim-bm --par` eller `--tekst`.

- Hook: gate / prate, gate / plate — rim-bm · multi
- Verse 1, A: henger / penger, låter / gråter, spørre / større — rim-bm · multi; fem / hjem — rim-bm
- Verse 1, B: tale / finale — rim-bm · multi; full / gull, stil / profil, ler / mer — rim-bm; innrim: «ler … mer» i bar 16
- Verse 2, B: borte / skjorte, såret / håret, fansen / dansen, ute / pute — rim-bm · multi
- Verse 2, A: plata / gata, tilbake / kake, alle / falle — rim-bm · multi; stort / fort — rim-bm
- Funn fra `--sjekk`: «benken» står fire ganger og «jakka» tre ganger i versene. Det er bevisste motiver som binder vers én og vers to sammen, ikke fyll. Assonansen borte / såret (80 %) går på tvers av to rimpar og teller ikke i skjemaet.

## Uttale

- **legende:** skal være le-GEN-de. Verktøyets anslag setter trykket på første stavelse. Hør etter om Suno gjør det samme.
- **naboen:** skal være NA-bo-en, med tre stavelser.
- **oppgangen:** skal være OPP-gang-en. Verktøyet anslår trykk på andre stavelse.
- **hvordan:** h-en er stum («vordan»).
- **t-skjorte:** skal være te-skjor-te, med tre stavelser i en linje på ti.

## Svakest

Bar fem og seks i vers én (grillen og sausen) skryter fra et annet sted enn vorset og løsner scenen litt. Et mulig kutt er å bytte dem ut med to bars fra kjøkkenet i samme flow, A=12, og på et nytt rimpar.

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
