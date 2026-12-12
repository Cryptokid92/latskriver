Rim: rim-bm

**Arbeidslogg:** `rim-bm --versjon` → 2.8.0, `rim-bm sol` virker. Private Hoggorm-referanser mangler i arbeidsmappa: `fornoyd/`, `ad-libs.md`, `style-bank.md` (og `tekststudie.md`, `spilleliste.md`, `studier/`, `artists/Hoggorm/studio/`). Jeg har derfor ikke sammenlignet med favorittene eller lest noen lyttelogger. Jeg har brukt den dokumenterte profilen og lest et utvalg av eksisterende tekster i `tekster/` for å unngå gjentakelser: `la-liga/04-penger-på-bordet`, `suno/hele-gjengen`, `tusenlapp`, `kontant` og `lomma-er-fææt`. Derfor unngår jeg «Hvem betaler? (Meg)», «lomma er fææt», klart/fart og «Ikke …»-broen. «Brukt før» i `--krok` sjekker mot `tekster/`, og ingen av kandidatene ble flagget.

## Pass én: konsept

1. **Premiss:** Hoggorm snakker i jeg-form. Det er fredag i Lystlunden, gjengen sitter på benken ved stranda, og han spanderer alt: griller, pizza, kasser og Vipps til alle. I vers én går pengene fort mens festen akkurat har begynt. I vers to har sola gått ned, kontoen står på null, og han går hjem langs Havna og ler av det.
2. **Sjangerprofil:** fest-drill, melodisk drill. Vers rappes og hooken synges, i hundre og førti BPM med halvtidsfølelse.
3. **Form:** Hoggorm med vers først. Verse 1 har seksten linjer, Chorus ti (to like krokblokker på fire linjer pluss to avslutningslinjer), Verse 2 ti linjer, deretter Chorus, Bridge på fire linjer, Chorus og Outro på to linjer.
4. **Tittel og krok:** **«Alt er på meg»**. Kroklinja er «Ta det, alt er på meg» (seks stavelser).
5. **Adresse:** jeg-rapport. Gjengen er kollektivet rundt ham, og i broen snakker han direkte til dem («dere»).
6. **Kontrast:** full fest mot tom konto. Skrytet («alt er på meg») blir motvekten til selvironien («lomma nådde bunnen»).
7. **Flowplan:** `Verse 1: A=12 (bar 1–8), B=11 (bar 9–16) · Verse 2: A=12 (bar 1–6), B=11 (bar 7–10) · Chorus/Outro: H=6 · Bridge: C=7`
8. **Rimskjema:** vers AABB med rene rim, og minst ett multi eller innrim per fire bars. Chorus er AABB AABB CC, Bridge AABB.
9. **Rimord til «meg»** (oppslag `rim-bm meg --vanlige`): nei, vei, hei, grei, way. Jeg valgte «nei», fordi «Ingen her sier nei» gir både rimet og festen. Det andre rimparet i kroken, Lystlunden / bunnen, er et rent multi (rim-bm).

## Krokverksted

Kandidater, kjørt i én omgang med `rim-bm --krok`:

| Stav. | Kandidat | Sluttrim · rene rim (vanlige) | Merknad |
|---|---|---|---|
| 6 | Ta det, alt er på meg | «æi» · 289 (37) | **valgt** |
| 4 | Alt er på meg | «æi» · 289 (37) | under fem stavelser |
| 5 | Runden er på meg | «æi» · 289 (37) | |
| 6 | Fredag i Lystlunden | «unnen» · multi · 379 (16) | reserve |
| 6 | Lomma nådde bunnen | «unnen» · multi · 346 (15) | reserve, brukt som kroklinje fire |
| 5 | Hvor ble det av alt? | «alt» · 426 (52) | |
| 9 | Klokka ni, og kontoen er tom | «om» · 411 (60) | |
| 9 | Tusen kroner, borte på ett blunk | «unk» · 35 (11) | |
| 6 | Blakk igjen, og jeg ler | «er» · 31 (18) | |
| 10 | Hele gjengen kom, og lomma er tom | «om» · 411 (60) | over ni stavelser, og «Hele gjengen» er en tidligere tittel |
| 8 | Spis og drikk, jeg tar regninga | «egninga» · multi · 110 (1) | |
| 8 | Fem hundre for hver, og jeg ler | «er» · 31 (18) | |
| 9 | Si det til Horten, alt er gratis | «is» · 867 (100) | |
| 10 | Kvitteringa er lengre enn stranda | «anna» · multi · 643 (14) | over ni stavelser, flyttet til vers to |

Ingen kandidater ble flagget som klisjé eller brukt før.

- **Valgt: «Ta det, alt er på meg».** Linja er både en ordre og en påstand og består krok-testen alene. Den har åpne vokaler («ta», «på») og et sluttord med mange vanlige rene rim, og den bærer skrytet som resten av låta ler av.
- **Reserve 1: «Fredag i Lystlunden».** Den har sterkt sted og multi, men er bare scene uten handling eller valg. Den står i kroken som linje tre.
- **Reserve 2: «Lomma nådde bunnen».** Den er en god selvironisk punchline, men fungerer bedre som svar på skrytet enn som tittel. Den står i kroken som linje fire.

## Pass to: refreng

```text
[Chorus]
Ta det, alt er på meg (yeah)         6
Ingen her sier nei (nei)             6
Fredag i Lystlunden (skrr)           6
Lomma nådde bunnen (haha)            6
Ta det, alt er på meg (yeah)         6
Ingen her sier nei (nei)             6
Fredag i Lystlunden (skrr)           6
Lomma nådde bunnen (haha)            6
Alt gikk fort, og jeg ler (haha)     6
Gjengen roper på mer (mer)           6
```

## Pass tre: ferdig tekst (lim rett inn i Suno)

```text
[Verse 1]
Gutta sitter samla på benken ved stranda (yeah)
Jeg kommer med to fulle poser i handa (handa)
Tenner tre griller, og ingen trenger å dra (ah)
De spør hva det koster, jeg sier bare «ta» (yeah)
Pizza til alle, noen tror jeg har vunnet (ey)
Nei, men halve sedlene er alt forsvunnet (haha)
Jeg vippser hver kompis, og alle sier takk (mmm)
Om en time er det bare meg som er blakk (blakk)
Den første kassa går tom på et kvarter (skrr)
Jeg henter en ny, og teller ikke fler (nei)
Saldoen synker som sola i fjorden (ooh)
Jeg ler, jeg har ikke mista humoren (humoren)
Siste pølsa går til han som kom for seint (ah)
Han får den reint gratis, og sånn er det meint (yeah)
Kom ned med en bunke, nå har jeg en mynt (mynt)
Klokka er ni, og festen har knapt begynt (brr)

[Chorus]
Ta det, alt er på meg (yeah)
Ingen her sier nei (nei)
Fredag i Lystlunden (skrr)
Lomma nådde bunnen (haha)
Ta det, alt er på meg (yeah)
Ingen her sier nei (nei)
Fredag i Lystlunden (skrr)
Lomma nådde bunnen (haha)
Alt gikk fort, og jeg ler (haha)
Gjengen roper på mer (mer)

[Verse 2]
Sola er nede, og Bastø har tent lysa (ooh)
Gjengen tar et kveldsbad, og ingen er pysa (pysa)
Jeg sjekker appen, og det står null komma null (ah)
Alt jeg har igjen er en halv pose med kull (kull)
Kvitteringa er lengre enn hele stranda (yeah)
Jeg bretter den til et fly som aldri landa (landa)
Alle roper navnet mitt over vannet (ey)
Siste ferja går, vi blir her som strandet (ah)
Går hjem langs Havna med lomma full av sand (yeah)
Neste fredag? Samme greia, hvis jeg kan (haha)

[Chorus]
Ta det, alt er på meg (yeah)
Ingen her sier nei (nei)
Fredag i Lystlunden (skrr)
Lomma nådde bunnen (haha)
Ta det, alt er på meg (yeah)
Ingen her sier nei (nei)
Fredag i Lystlunden (skrr)
Lomma nådde bunnen (haha)
Alt gikk fort, og jeg ler (haha)
Gjengen roper på mer (mer)

[Bridge]
Kronene kommer og går (går)
Gutta står her neste år (yeah)
Hvem vil ha en runde til? (hvem?)
Jeg veit jo hva dere vil (ah)

[Chorus]
Ta det, alt er på meg (yeah)
Ingen her sier nei (nei)
Fredag i Lystlunden (skrr)
Lomma nådde bunnen (haha)
Ta det, alt er på meg (yeah)
Ingen her sier nei (nei)
Fredag i Lystlunden (skrr)
Lomma nådde bunnen (haha)
Alt gikk fort, og jeg ler (haha)
Gjengen roper på mer (mer)

[Outro]
Ta det, alt er på meg (meg)
Fredag i Lystlunden (yeah)
```

**Stilprompt (Suno, Style):**

```text
Melodic drill, party drill, 140 BPM half-time bounce, sliding 808 bass, skippy drill hi-hats and syncopated snares, bright plucked synth melody, crowd chant ad-libs on the hook, dry upfront vocals, clear native Norwegian pronunciation
```

**Exclude:**

```text
acoustic guitar, ballad, lo-fi, slow tempo
```

**Oppsett:** Vocal Gender `—` (bruk egen Voice), Max Mode på, Audio Influence rundt 75.

## Stavelser (hovedvokal, ad-libs holdt utenfor)

- Verse 1 — A=12: 12 12 12 12 | 12 12 12 12 · B=11: 11 11 11 11 | 11 11 11 11
- Chorus (alle tre) — H=6: 6 6 6 6 | 6 6 6 6 | 6 6
- Verse 2 — A=12: 12 12 12 12 | 12 12 · B=11: 11 11 | 11 11
- Bridge — C=7: 7 7 7 7
- Outro — H=6: 6 6
- Ad-libs: én parentes på slutten av hver linje, med ekko av siste ord i omtrent én av fem (handa, blakk, humoren, mynt, pysa, kull, landa, og nei og mer i hvert refreng).

## Rimlogg

Alle parene er rene rim med treff i `rim-bm --tekst`/`--par`, og stavelsestallene er bekreftet av `rim-bm --tekst --sjekk --profil hoggorm` på en kontrollkopi med flowmerker.

- **Krok:** meg / nei · Lystlunden / bunnen (multi) · ler / mer
- **Vers 1, A:** stranda / handa (multi) · dra / ta · vunnet / forsvunnet (multi) · takk / blakk
- **Vers 1, B:** kvarter / fler · fjorden / humoren (multi) · seint / meint, pluss innrim reint · mynt / begynt
- **Vers 2:** lysa / pysa (multi) · null / kull · stranda / landa (multi) · vannet / strandet (multi) · sand / kan
- **Bridge:** går / år · til / vil
- Rapporten melder assonans for stranda / vannet og vannet / sand (67 %). Det er ikke brukt som rim.
- Sjekken var ellers grønn. Den eneste merknaden var at «kveldsbad» ikke står i ordbanken; det er en vanlig sammensetning og står bevisst.

## Uttale

- **Lystlunden:** trykket ligger på «Lyst-». Rimet mot «bunnen» bæres av «-lunden» med bitrykk. Verktøyets trykkanslag er stavelse to, og det er heuristisk.
- **Bastø:** trykket ligger på «Bast-». rim-bm anslår feil stavelse, men ordet står ikke i rimposisjon.
- **seint / reint / meint:** Vestfold- og Oslo-former med «æi»-lyd. Ikke normaliser dem til sent/rent/ment, ellers ryker rimet.
- **veit:** talemålsform, uttales «væit».
- **vippser:** uttales «vipser».

## Svakest

Verse 2, linje sju og åtte («Alle roper navnet mitt over vannet / Siste ferja går, vi blir her som strandet») er det løseste bildet. «Strandet» er litt stivt, og «siste ferja» er en påstand om Bastø-rutene som ikke er sjekket. Mulig kutt: stryk begge linjene. Da får Verse 2 åtte linjer (A=12 ×6, B=11 ×2) og ligger fortsatt innenfor profilen.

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
