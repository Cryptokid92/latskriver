## Pass én: konsept

**Rim: rim-bm** (2.8.0, kjørt med `python3 dicts/rim-bm`. `sol` gav treff, så oppslaget virker.)

Arbeidslogg: Disse filene finnes ikke i arbeidsmappa: `fornoyd/`, `ad-libs.md`, `style-bank.md`, `tekststudie.md`, `spilleliste.md`, `studier/` og `artists/Hoggorm/studio/`. Jeg har derfor ikke sammenlignet med favorittene. Jeg har lest et utvalg i `tekster/` («Alt på mute», «Tungt i jakka», «Hele gjengen») for stil og for å unngå gjenbruk. Jeg fant ingen utfylte lyttelogger. Kroken er kjørt gjennom `--krok`, som sjekker mot `tekster/`.

1. **Premiss:** Hoggorm rygger bilen ned på brygga i Havna en vinternatt. Gutta kommer én og én, og bilen blir stua. I vers to har klokka passert fire. De kjører en runde rundt HÅN, og ingen vil være den første som drar. Han går fra å vente til å bestemme at de gjør det igjen neste gang det snør.
2. **Sjangerprofil:** Melodisk drill, 140 BPM. Versene rappes halvt sunget, og kroken synges.
3. **Form (Hoggorm, vers først):** Verse 1 har 16 linjer. Chorus har to krokblokker på 4 + 4 linjer og 2 avslutningslinjer. Verse 2 har 8 linjer. Så kommer Chorus, Bridge på 4 linjer, Chorus og Outro på 2 linjer.
4. **Tittel og krok:** «Ingen kaster loss».
5. **Adresse:** Jeg-rapport med «vi» om gjengen. Det er ingen du-adressat.
6. **Kontrast:** Ferja som kaster loss mot gutta som blir. Kulde ute og varme i bilen.
7. **Flowplan:** Verse 1 har A=10 (bar 1–8) og B=12 (bar 9–16). Verse 2 har A=10 (bar 1–4) og B=12 (bar 5–8). Chorus har H=5 i kroklinjene og C=9 i avslutningen. Bridge har D=7.
8. **Rimskjema:** Versene er AABB hele veien. Chorus er AAAA AAAA BB på «åss» og «i». Bridge er AABB.
9. **Rimord til «loss»** (oppslag `rim-bm loss --vanlige`): oss, slåss, tross, moss, kloss. Jeg valgte oss og slåss. «Moss» er ikke på stedslista i profilen, så jeg droppet det.

Fakta: Teksten bygger bare på det briefen sier, altså vinternatt, Havna og gamle venner som holder sammen. Den har ingen eks, ingen konflikt, ingen jobb, ingen barn og ingen mamma. Våpen og dop er ikke med. «Fire mann» er en scenedetalj og ikke en biografisk påstand. Juster antallet hvis gjengen er større.

## Krokverksted

Fjorten kandidater ble kjørt i én `rim-bm --krok`-kjøring. Ingen var brukt før, og ingen sto på klisjélista.

| Stav. | Kandidat | Vinkel | Sluttrim | Rene rim (vanlige) |
|---|---|---|---|---|
| 5 | **Ingen kaster loss** | vri på uttrykk | åss | 36 (13) |
| 5 | Havna holder oss | påstand | åss | 37 (13) |
| 5 | Fortøyd i Havna | bilde | avna, multi | 81 (1) |
| 7 | Minus ti, ingen går hjem | tall | em | 737 (67) |
| 8 | Hvem står igjen når ferja går? | spørsmål | år | 452 (66) |
| 6 | Hold motoren i gang | ordre | ang | 404 (38) |
| 7 | Fire mann på samme benk | tall og bilde | enk | 26 (4) |
| 8 | Is på kaia, varmt i bilen | bilde | ilen, multi | 234 (10) |
| 7 | Ring når du er på kaia | direkte tale | aia, multi | 8 (0) |
| 7 | Samme gutta, samme kai | bilde | ai | 46 (13) |
| 7 | Snøen legger seg, vi blir | påstand | ir | 195 (40) |
| 5 | Bastø går, vi blir | bilde | ir | 195 (40) |
| 6 | Klokka tre i Havna | klokkeslett | avna, multi | 81 (1) |
| 7 | Si til gutta: vi står her | direkte tale | ær | 828 (82) |

- **Valgt: «Ingen kaster loss».** Det er en vri på å kaste loss, og ferja gjør nettopp det mens gutta blir. På fem stavelser kan den synges på ett åndedrag. Den bærer et rent rim med «Havna holder oss» og «La kulda få slåss», og den består krok-testen fordi den er et valg.
- **Reserve 1: «Fortøyd i Havna».** Bildet er sterkt, men «avna» har bare ett vanlig rim, så kroken får ikke noe rimpar.
- **Reserve 2: «Minus ti, ingen går hjem».** Den er konkret, men «ingen går hjem» ligger for nær «Hele gjengen». Den flyttet ned som avslutningslinje i stedet.

## Pass to: refreng

```text
[Chorus]
Ingen kaster loss (nei)                    5
Havna holder oss (oss)                     5
La kulda få slåss (brr)                    5
Ingen kaster loss (loss)                   5
Ingen kaster loss (nei)                    5
Havna holder oss (oss)                     5
La kulda få slåss (brr)                    5
Ingen kaster loss (loss)                   5
Lyset fra ferja, det glir forbi (forbi)    9
Fire mann i bilen, minus ti (ah)           9
```

Ad-libs er ikke med i tellingen. Trykket faller på IN-gen KAS-ter LOSS, HAV-na HOL-der OSS og la KUL-da få SLÅSS, så alle tre linjene lander trykket på sluttordet.

## Pass tre: ferdig tekst (lim inn i Suno)

```text
[Verse 1]
Rygga ned på brygga, ruta er hvit (hvit)
Kaia er tom, men gutta kommer hit (yeah)
Frostrøyken ligger tungt over sjøen (brr)
Bastø går ut, forsvinner i snøen (skrr)
Lys i bakspeilet, første mann er her (ah)
Hetta opp, samme jakka, samme klær (klær)
Han slenger seg inn med snø på lua (brr)
Varmen på fullt, no er bilen stua (ah)
To til kommer gående opp fra Lystlunden (yeah)
Is i skjegget, og pusten står ut av munnen (ah)
Gamle gutta på kaia, bare flere år (år)
Ingen sier det, men alle veit hvor vi står (mmm)
Snakker ikke penger, ser ikke på klokka (nei)
Det vi har mellom oss, kan ingenting rokka (ah)
Hender rundt koppen, vi slipper ikke taket (nei)
Isen tar Havna, vi står på samme flaket (flaket)

[Chorus]
Ingen kaster loss (nei)
Havna holder oss (oss)
La kulda få slåss (brr)
Ingen kaster loss (loss)
Ingen kaster loss (nei)
Havna holder oss (oss)
La kulda få slåss (brr)
Ingen kaster loss (loss)
Lyset fra ferja, det glir forbi (forbi)
Fire mann i bilen, minus ti (ah)

[Verse 2]
Klokka er fire, vi ruller rundt HÅN (ah)
Deler på bensin, ingen ber om lån (nei)
Rom i baksetet, og gata er tom (yeah)
Spør ingen om hvorfor, vi bare kom (kom)
Første ferja tuter, men det er mørkt ennå (brr)
Alle venter på at noen andre skal gå (ah)
Lover ingenting, vi trenger ikke ordet (nei)
Neste gang det snør, står bilen her i sporet (sporet)

[Chorus]
Ingen kaster loss (nei)
Havna holder oss (oss)
La kulda få slåss (brr)
Ingen kaster loss (loss)
Ingen kaster loss (nei)
Havna holder oss (oss)
La kulda få slåss (brr)
Ingen kaster loss (loss)
Lyset fra ferja, det glir forbi (forbi)
Fire mann i bilen, minus ti (ah)

[Bridge]
Sett fra ferja er vi små (ah)
Fire prikker som blir stå (stå)
Telle vintre, telle år (år)
Vi står her når isen går (mmm)

[Chorus]
Ingen kaster loss (nei)
Havna holder oss (oss)
La kulda få slåss (brr)
Ingen kaster loss (loss)
Ingen kaster loss (nei)
Havna holder oss (oss)
La kulda få slåss (brr)
Ingen kaster loss (loss)
Lyset fra ferja, det glir forbi (forbi)
Fire mann i bilen, minus ti (ah)

[Outro]
Havna holder oss (oss)
Ingen kaster loss (mmm)
```

**Suno-stil** (eget felt):

```text
Melodic drill, UK drill, 140 BPM, dark cold winter-night mood, haunting minor-key piano melody upfront, sparse icy synth pads, sliding sub-heavy 808, syncopated drill hi-hats, hard drill snare, half-sung half-rapped verses, sung anthemic hook, light autotune, close dry vocal mix, clear Norwegian Bokmål diction
```

**Exclude:**

```text
english vocals, swedish, danish, nynorsk, foreign accent, mumbled vocals, choir, gang chants, acoustic guitar, rock, pop, party
```

Innstillinger: Vocal Gender `—` (bruk egen Voice), Max Mode på, Audio Influence rundt 75.

## Stavelser per seksjon

- Verse 1, A=10: 10 10 10 10 | 10 10 10 10
- Verse 1, B=12: 12 12 12 12 | 12 12 12 12
- Chorus (×3), H=5: 5 5 5 5 | 5 5 5 5 · C=9: 9 9
- Verse 2, A=10: 10 10 10 10 · B=12: 12 12 12 12
- Bridge, D=7: 7 7 7 7
- Outro, H=5: 5 5

Ad-libs står i parentes bak hver linje og er ikke med i tellingen. Omtrent én av fem er ekko (hvit, klær, år, flaket, kom, sporet, oss, loss, forbi, stå).

## Rimlogg

Alle parene er sjekket med rim-bm, i `--tekst --sjekk --profil hoggorm` og med `--par`.

- Verse 1, bar 1–8: hvit / hit · sjøen / snøen (multi) · her / klær · lua / stua (multi). Innrim i bar 1: rygga / brygga (multi, `--par`).
- Verse 1, bar 9–16: Lystlunden / munnen (multi) · år / står · klokka / rokka (multi) · taket / flaket (multi).
- Chorus: loss / oss / slåss på «åss», med tittelen i rimparet · forbi / ti.
- Verse 2: HÅN / lån · tom / kom, med innrim rom / tom (merket av `--tekst`) · ennå / gå · ordet / sporet (multi).
- Bridge: små / stå · år / går, med innrim står / går.
- Manuell vurdering: «Lystlunden» har hovedtrykk på LYST. Rimet sitter på andre ledd («-lunnen»), og det låter rent mot «munnen».
- Assonans er ikke brukt som rim. `--tekst` meldte bare HÅN / tom (70 %) som tilfeldig vokalklang.

## Uttale

- **no** (= nå) står ikke i ordbanken. Suno kan synge det som engelsk «no». Hvis det skjer, er tiltaket en oppføring i `uttale.txt`, ikke lydstaving.
- **HÅN**: Suno kan bokstavere H-Å-N. Planlagt uttale er «hån», én stavelse.
- **Lystlunden**: d-en er stum («lystlunnen»).
- **veit**: Oslo- og Vestfold-form, skal ikke normaliseres til «vet».
- **kulda**: trykket på første stavelse, KUL-da.

## Svakest

«Fire prikker som blir stå» i broen er det svakeste stedet. Dialektformen «blir stå» kan låte som en grammatikkfeil hvis Suno synger den stivt. Et mulig bytte er «Fire prikker, ingen går». Da må rimparet i linje tre og fire endres, siden «går» allerede avslutter broen.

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
