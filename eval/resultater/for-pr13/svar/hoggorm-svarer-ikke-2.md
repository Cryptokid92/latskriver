## Pass én: konsept

**Rim: rim-bm** (`rim-bm 2.8.0`, `rim-bm sol` virker)

Lest: `tekster/` (blant annet «Alt på mute», «Alle vil ha litt», «Lydløs», «Ikke på telefon» og «Telefonen lyser») og `maler/lyttelogg.md`. Disse mangler i arbeidsmappa: `fornoyd/`, `ad-libs.md`, `style-bank.md`, `tekststudie.md`, `spilleliste.md` og `studier/`. Jeg har ikke sammenlignet med favorittene, og jeg fant ingen utfylte lyttelogger. Ad-libs følger den dokumenterte profilen.

1. **Premiss:** Hoggorm har vært han som alltid stilte opp. Han henta folk på ferja og kjørte dem til Borre. Nå ligger telefonen med skjermen ned, og han lar den gå. I vers 1 skjer det hjemme ved koppen, med historien bak. I vers 2 er det fredag: han legger telefonen i skuffen, går ut og sover gjennom natta. Temperaturen er sliten og rolig, ikke hevn. «Alt på mute» og «Alle vil ha litt» tok samme tema kaldt og skrytende, så her er det bevisst en annen vinkel.
2. **Sjangerprofil:** mørk R&B-drill og melodisk drill, nittito BPM. Versene halvrappes, og kroken synges.
3. **Form (vers først):** Verse 1 har seksten linjer → Chorus har ti (dobbel krok-blokk med fire pluss fire linjer, deretter to avslutningslinjer) → Verse 2 har åtte → Chorus → Bridge har fire → Chorus → Outro har to.
4. **Tittel og krok:** «Face down på bordet», valgt i krokverkstedet under.
5. **Adresse:** jeg-rapport til et generelt «du». Du-et er hver enkelt av dem som bare ringer når de trenger noe.
6. **Kontrast:** før og nå. Før var han den som alltid kom, nå er han den som lar den ligge.
7. **Flowplan:** `Verse 1: A=10 (linje 1–8), B=12 (linje 9–16) · Verse 2: B=12 (linje 1–4), A=10 (linje 5–8) · Chorus: H=5–7 · Bridge: C=8/7`
8. **Rimskjema:** AABB i alle seksjoner. Kroken har AABB AABB CC.
9. **Rimord til «bordet»** (oppslag `rim-bm bordet --vanlige`): ordet, sporet, kontoret og alvoret. For «trenger» (oppslag): lenger, penger og henger.

Valg jeg har gjort: Tjenestene i vers 1 er illustrasjoner av det briefen sier, ikke bekreftede hendelser. Det gjelder ferja klokka tre, skyssen til Borre og meldinga som ble «sett». Bytt dem ut hvis de ikke stemmer med livet hans. Det er ingen eks, ingen konflikt, ingen familie og ingen jobb i teksten.

## Krokverksted

`rim-bm --krok` er kjørt på tretten kandidater. Ingen ble flagget som klisjé eller som brukt før i `tekster/`.

| Kandidat | Vinkel | Stav. | Sluttrim · rene rim (vanlige) |
|---|---|---|---|
| Face down på bordet | konkret bilde | 6* | «oret» · multi · 321 (23) |
| Let it ring | ordre | 3 | «ing» · 13 (12) · utenfor fem til ni |
| Du ringer bare når det brenner | vri på uttrykk | 9 | «enner» · multi · 500 (46) |
| Hvor var du i går | spørsmål | 5 | «år» · 452 (66) |
| Tre tapte anrop | tall | 5 | «op» · 120 (21) |
| Kan du, kan du, kan du | direkte tale | 6 | «u» · 392 (41) |
| Only when you need me | påstand | 9 | «e» · 409 (55) |
| Jeg er ikke ditt nødnummer | vri | 8 | «ummer» · multi · 192 (16) |
| Seen klokka tre | klokkeslett | 5 | «e» · 408 (54) |
| Lest, ikke svart | påstand | 4 | «art» · 583 (58) · utenfor fem til ni |
| Ring når du savner | ordre | 5 | «avner» · multi · 55 (4) |
| Ikke nå, ikke no | ordre | 6 | «o» · 880 (191) |
| Du ringer når du trenger | påstand | 7 | «enger» · multi · 404 (40) |

\*rim-bm leser «face» som to stavelser. Planlagt uttale er «fæis daun», så linja har fem stavelser.

Strøket: «Let it ring» og «Lest, ikke svart» er for korte som tittellinje. «Hvor var du i går», «Ikke nå, ikke no» og «Only when you need me» er bare stemning eller en ren engelsk setning. «Ikke nå, ikke no» ligner dessuten det utbrukte «Ikke … / Ikke …»-mønsteret. «Ring når du savner» har for få vanlige rim. «Kan du, kan du» og «Tre tapte anrop» ble detaljer i versene i stedet.

- **Valgt: «Face down på bordet».** Linja har en handling og et bilde du kan se. Engelsk i kroken treffer briefen, og «bordet / ordet» gir et rent multi med mange vanlige rim. «Skjermen ned» finnes som bidetalj i «Lydløs» og «Ingen over vårt tak», men ikke som krok.
- **Reserve 1: «Jeg er ikke ditt nødnummer».** Det er en sterk vri, men den tapte fordi «nødnummer» er en tung sammensetning å holde tonen på, og den har bare seksten vanlige rene rim.
- **Reserve 2: «Du ringer bare når det brenner».** Den tapte fordi den ligger på ni stavelser og er en påstand uten bilde. Kjernen brukes i kroklinje tre.

## Pass to: refreng

```text
[Chorus]
Face down på bordet (yeah)          5
Du får ikke ordet (nei)             6
Du ringer når du trenger (ah)       7
Jeg tar den ikke lenger (lenger)    7
Face down på bordet (yeah)          5
Du får ikke ordet (nei)             6
Du ringer når du trenger (ah)       7
Jeg tar den ikke lenger (lenger)    7
Let it ring, let it ring (ooh)      6
Du får ikke en ting (nei)           6
```

## Pass tre: ferdig tekst (lim inn i Suno)

```text
[Verse 1]
Telefonen ved koppen vibrerer (yeah)
Jeg ser navnet, og jeg ignorerer (mmm)
Hver melding starter med samme «kan du» (ah)
Jeg var han som alltid kom, kan du tru (tru)
Ferja la til, jeg sto der og venta (yeah)
Klokka tre, og du ville bli henta (ah)
Kjørte deg til Borre på en tom tank (brr)
Fikk en tommel opp, kontoen sto blank (blank)
Jeg skrev til deg én gang, og fikk tilbake «sett» (yeah)
Det sa mer enn noe ord, du gjorde det lett (ah)
No lar jeg den surre til rommet blir stille (shh)
Du ringte for skyss, men aldri for å chille (nei)
Jeg er ikke sur, det er bare det jeg ser (mmm)
Du får en tjeneste, og så ber du om mer (mer)
Jeg slår den ikke av, jeg lar den bare gå (yeah)
Den lyser helt til skjermen gir opp og blir grå (ah)

[Chorus]
Face down på bordet (yeah)
Du får ikke ordet (nei)
Du ringer når du trenger (ah)
Jeg tar den ikke lenger (lenger)
Face down på bordet (yeah)
Du får ikke ordet (nei)
Du ringer når du trenger (ah)
Jeg tar den ikke lenger (lenger)
Let it ring, let it ring (ooh)
Du får ikke en ting (nei)

[Verse 2]
Fredag kveld, tre tapte og en «er du våken» (yeah)
Jeg legger den i skuffen, går ut i tåken (ah)
Lystlunden er stille, bare gruset og meg (mmm)
Ingen ber om noe, og ingen får et nei (nei)
Jeg går en tur ned mot Karljohansvern (yeah)
Skjermen ligger hjemme, liten og fjern (ah)
Skuffen har surra i hele natta (brr)
Sov gjennom alt, og no har jeg fatta (fatta)

[Chorus]
Face down på bordet (yeah)
Du får ikke ordet (nei)
Du ringer når du trenger (ah)
Jeg tar den ikke lenger (lenger)
Face down på bordet (yeah)
Du får ikke ordet (nei)
Du ringer når du trenger (ah)
Jeg tar den ikke lenger (lenger)
Let it ring, let it ring (ooh)
Du får ikke en ting (nei)

[Bridge]
Ring meg bare for å høre (ooh)
Aldri for at jeg skal kjøre (nei)
Trenger du noe igjen (ah)
Veit du hvor den ligger, venn (shh)

[Chorus]
Face down på bordet (yeah)
Du får ikke ordet (nei)
Du ringer når du trenger (ah)
Jeg tar den ikke lenger (lenger)
Face down på bordet (yeah)
Du får ikke ordet (nei)
Du ringer når du trenger (ah)
Jeg tar den ikke lenger (lenger)
Let it ring, let it ring (ooh)
Du får ikke en ting (nei)

[Outro]
Face down på bordet (yeah)
Let it ring (ring)
```

**Stavelser** (hovedvokal, ad-libs er holdt utenfor tellinga):
Verse 1 — A=10: 10 10 10 10 | 10 10 10 10 · B=12: 12 12 12 12 | 12 12 12 12 · Chorus — H: 5 6 7 7 | 5 6 7 7 | 6 6 · Verse 2 — B=12: 12 12 12 12 · A=10: 10 10 10 10 · Bridge — C: 8 8 7 7 · Outro — 5 3

Ad-libs står på slutten av hver linje. Ekko av siste ord er brukt omtrent én gang av fem: tru, blank, mer, lenger, fatta, ring.

## Rimlogg

- **Krok:** «bordet / ordet» (multi), «trenger / lenger» (multi) og «ring / ting». Alle er rim-bm-treff.
- **Verse 1, A:** «vibrerer / ignorerer» (multi), «du / tru», «venta / henta» (multi) og «tank / blank». Alle er rim-bm-treff.
- **Verse 1, B:** «sett / lett», «stille / chille» (multi, no/en via egne-ord «tsjille»), «ser / mer» med innrim «ber», og «gå / grå». Alle er rim-bm-treff.
- **Verse 2:** «våken / tåken» (multi), «meg / nei» (lydrim), «Karljohansvern / fjern» og «natta / fatta» (multi). Alle er rim-bm-treff.
- **Bridge:** «høre / kjøre» (multi) og «igjen / venn» (lydrim). Begge er rim-bm-treff.
- **Krav:** Hver firebarsgruppe i versene har minst ett multi eller innrim. Ingen assonans er brukt som rim.
- **Kontroll:** `rim-bm --tekst --sjekk --profil hoggorm` på en kontrollkopi med flowmerker. Alle flowblokker er jevne, og verktøyet fant ingenting utenom uttalevarselet under.

## Uttale

- **«Face down»:** planlagt «fæis daun», to stavelser. Ordene står verken i ordbanken eller i `egne-ord.txt`. Forslag: legg inn `face fæis` og `down daun` i `egne-ord.txt`. Jeg har ikke endret fila.
- **«no»** (= nå): Suno kan synge det som engelsk «no». Ved feil kan du bytte til «nå».
- **«Karljohansvern»:** sjekk at navnet ikke deles opp feil. Rimet «vern / fjern» står på siste stavelse.
- **«kan du tru»:** «tru» er talespråk for «tro» og kan bli sunget som «tre». Lytt etter det.

## Svakest

«Fikk en tommel opp, kontoen sto blank» (Verse 1, linje 8): Folk sier «blakk» om en tom konto, så «blank» heller mot nødrim. Mulig løsning: kutt linjeparet 7–8 og la blokk A slutte på «henta». Da må vers 1 ned til fjorten linjer, noe profilen tillater.

## Suno

Stilprompt:

```text
Dark R&B drill, melodic drill, 92 BPM, minor key, sparse late-night piano melody upfront, warm Rhodes chords, deep sliding 808, syncopated UK drill hi-hats, dry rimshot snare, close dry vocal mix, light autotune on the hook, clear Norwegian Bokmål diction
```

Ekskluder:

```text
pop, rock, choir, acoustic guitar, party, gang chants, nynorsk, swedish, danish
```

Innstillinger: Voice er hans egen, Vocal Gender `—`, Max Mode på og Audio Influence rundt syttifem. Det som limes inn i Suno, er bare kodeblokka under «Pass tre».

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
