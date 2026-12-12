Rim: rim-bm

**Arbeidslogg:** rim-bm 2.8.0 (`--versjon` og `rim-bm sol` virket). `tekststudie.md`, `spilleliste.md` og `studier/` finnes ikke i arbeidsmappa. Fant ingen utfylte lyttelogger i `tekster/`. Briefen nevner ikke Hoggorm, så jeg har brukt de generelle reglene. Mine valg: bryllupet er et felles bekjentskaps bryllup, og vennene står på samme bord. Det er et jeg-du-forhold uten kjønn, så teksten passer hvilken som helst stemme.

## Pass én: konsept

1. **Premiss:** Jeg-personen havner ved siden av en gammel venn i et bryllup. I vers én sitter de i middagen og snakker høflig om renta og unger. I vers to står de ute ved bilen klokka ett og stiller spørsmålet som aldri ble stilt («hvorfor ringte du aldri tilbake?»). Deretter går de inn og danser til den gamle låta. Outroen ender med en beslutning: en telefon på tirsdag.
2. **Sjangerprofil:** blandet. Versene rappes og refrenget, pre-refrenget og broen synges. Nittifem BPM.
3. **Form (sangform A, blandet):** Verse 1 (åtte bars) → Pre-Chorus (to) → Chorus (seks) → Verse 2 (åtte bars) → Pre-Chorus (to) → Chorus (seks) → Bridge (fire) → Chorus (seks) → Outro (to). Det er seksten verslinjer.
4. **Tittel og krok:** «Skål for de to vi var».
5. **Adresse:** jeg til et bestemt du, den gamle vennen. Linja i vers to er vennens direkte tale.
6. **Kontrast:** før og nå (mopeden og den våte sementen mot renta, ungene og hagen), og inne og ute.
7. **Flowplan:** `Verse 1: A=10 (bar 1–4), B=13 (bar 5–8) · Verse 2: A=10 (bar 1–4), B=13 (bar 5–8) · Pre-Chorus: P=9 · Chorus: sunget 6–8 · Bridge: sunget 7–8 · Outro: O=10`. Skiftet fra A til B i bar fem er et planlagt flowskifte der rappen strammes til.
8. **Rimskjema:** Vers AABBCCDD · Pre-Chorus AA · Chorus AABBAA (kroken på A) · Bridge AABB · Outro AA.
9. **Rimord til «var»:** jeg slo opp `rim-bm var --vanlige` og fikk blant annet *far, svar, par, bar, tar*. Jeg brukte far og svar.

## Krokvalg

Jeg kjørte fjorten kandidater gjennom `rim-bm --krok`. Ingen av dem var klisjé eller brukt før.

- **Valgt: «Skål for de to vi var»** (6 stavelser, «ar», 148 vanlige rene rim). Den er en ordre og en adresse på en gang, den passer rett inn i bryllupet, og den lange a-en i «var» er åpen og kan holdes.
- Reserve: «Til livet skilte oss ad» (7, «ad», 32 vanlige). Det er en fin vri på bryllupsløftet, men linja konstaterer et tap og er ikke et valg. Den har også få vanlige rim.
- Reserve: «Navnet ditt står ved siden av mitt» (9, «itt»). Bildet med bordkortet er konkret, men linja ligger i øvre grense for lengde og ender på en kort, lukket i. Bildet fikk heller åpne vers én og outroen.

## Pass to: refreng

```text
[Pre-Chorus]
Noen slår en gaffel mot et glass (9)
og alle reiser seg på sin plass (9)

[Chorus]
Skål for de to vi var (6)
mens bruden danser med sin far (8)
Ingen slengte igjen en dør (8)
vi ringte sjeldnere enn før (8)
Skål for de to vi var (6)
la glasset være svar (6)
```

## Pass tre: ferdig tekst

```text
[Verse 1]
Bordkortet mitt står ved siden av ditt
Du hilser med hånda og smiler litt
Du har knappet igjen hele vesten
min dress er lånt, den verste i festen
Vi prater om renta som to som så vidt er kjent
men en gang skrev vi navna våre i våt sement
Du viser meg bilder av ungene og hagen
jeg viser deg arret fra mopeden på magen

[Pre-Chorus]
Noen slår en gaffel mot et glass
og alle reiser seg på sin plass

[Chorus]
Skål for de to vi var
mens bruden danser med sin far
Ingen slengte igjen en dør
vi ringte sjeldnere enn før
Skål for de to vi var
la glasset være svar

[Verse 2]
Klokka ett står vi ute ved bilen
du skrur helt av lyden på mobilen
«Hvorfor ringte du aldri tilbake?»
Jeg svarer med munnen full av kake
Jeg svelger, sier at jeg trodde du ble for stor
du trodde det samme om meg, nesten ord for ord
Inne har noen satt på den gamle låta vår
vi slår oss løs på gulvet, ingen av dem forstår

[Pre-Chorus]
Noen slår en gaffel mot et glass
og alle reiser seg på sin plass

[Chorus]
Skål for de to vi var
mens bruden danser med sin far
Ingen slengte igjen en dør
vi ringte sjeldnere enn før
Skål for de to vi var
la glasset være svar

[Bridge]
De lovet alt foran presten
et ja for hele resten
Vi sa aldri sånne ting
og bar aldri noen ring

[Chorus]
Skål for de to vi var
mens bruden danser med sin far
Ingen slengte igjen en dør
vi ringte sjeldnere enn før
Skål for de to vi var
la glasset være svar

[Outro]
Bordkortet ditt ligger i lomma mi
jeg ringer deg på tirsdag klokka ti
```

**Stavelser:** Verse 1 — A=10: 10 10 10 10 | B=13: 13 13 13 13 · Pre-Chorus — P=9: 9 9 · Chorus — 6 8 8 8 6 6 · Verse 2 — A=10: 10 10 10 10 | B=13: 13 13 13 13 · Bridge — 8 7 7 7 · Outro — O=10: 10 10. Det er ingen ad-libs. Jeg kjørte `rim-bm --tekst --sjekk` med flowmerker i en kontrollkopi, og flowtallene stemmer med telleplanen.

## Rimlogg

- Vers 1: ditt/litt og kjent/sement — rim-bm. vesten/festen og hagen/magen — rim-bm · multi.
- Vers 2: bilen/mobilen og tilbake/kake — rim-bm · multi. stor/ord — rim-bm på lyd («ord» uttales med stum d), men ikke på skrift. vår/forstår — rim-bm, med innrim slår → forstår (merket av `--tekst`).
- Refreng: var/far, var/svar og dør/før — rim-bm. Kroken gjentas og teller ikke som et nytt par.
- Pre-Chorus glass/plass, Bridge presten/resten (multi) og ting/ring, Outro mi/ti — alle rim-bm.
- Forkastet: ingenting/ring ga ikke treff i rim-bm (trykket ligger på «ing-»), så broen ble skrevet om til ting/ring.
- Assonans som ble meldt (stor/vår, 70 %) står på nabolinjer og bærer ikke noe i rimskjemaet.

## Uttale

- «sjeldnere»: d-en er stum, uttales «sjelnere».
- «hvorfor»: h-en er stum.
- «igjen» (refreng og vers 1): gj uttales j.
- «låta»: rim-bm finner ikke ordet i ordbanken. Det er vanlig bokmål, men sjekk at det synges «lå-ta».
- «Bordkortet»: rd-en i åpningslinja kan bli for hard. Lytt etter det.

## Svakest

Broens presten/resten bruker samme rimlyd («esten») som vesten/festen i vers én. Ordene er ulike, men lyden kan høres ut som en gjentakelse. Hvis det skurrer, bytt paret i vers én. Mulig kutt: pre-refrenget før andre refreng, slik at vers to går rett i «Skål for de to vi var» og låta blir strammere.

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
