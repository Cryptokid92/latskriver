Rim: rim-bm (rim-bm 2.8.0, kjørt lokalt med `python3 dicts/rim-bm`; `--versjon` og `sol` virket)

**Arbeidslogg, kort:** `fornoyd/`, `ad-libs.md`, `style-bank.md`, `tekststudie.md`, `spilleliste.md`, `studier/` og `artists/Hoggorm/studio/` finnes ikke i arbeidsmappa. Derfor er ingen favoritter sammenlignet, og jeg har brukt den dokumenterte Hoggorm-profilen. Det finnes heller ingen utfylte lyttelogger å lære av. Jeg har lest `tekster/` (la-liga, sommer og noen fra suno) for ad-lib-stil, og søkt der etter ferje og Bastø. Ferja er nevnt før, men bare i enkeltlinjer, aldri som krok eller hovedbilde. `--krok --fasit tekster` fant ingen tidligere bruk av kroken.

## Pass én: konsept

1. **Premiss:** Hoggorm står ved rekka på Bastø-ferja en sommernatt og ser Horten bli mindre. Han drar, men han vet at han kommer tilbake. Vers 1 er avgangen: rekka, mobilen og Karljohansvern som forsvinner. I vers 2 møter han den andre ferja midt på fjorden, går i land i Moss og bestemmer seg: dette er bare et stopp. Grunnen til at han drar blir ikke diktet opp.
2. **Sjangerprofil:** Melodisk drill, 140 BPM med halvtakts-bounce. Versene rappes, refrenget synges.
3. **Form:** Hoggorm-profilen med refrenget først. [Intro] 2 linjer → [Chorus] 10 (dobbel krok-blokk på 4+4, deretter 2 avslutningslinjer) → [Verse 1] 8 → [Chorus] 10 → [Verse 2] 8 → [Bridge] 4 → [Chorus] 10 → [Outro] 2.
4. **Tittel og krok:** **«Alltid tilbake»**, som står i kroklinja «Ferja går alltid tilbake» (8 stavelser).
5. **Adresse:** Jeg-rapport. I broen snakker han direkte til Horten.
6. **Kontrast:** Det som er bak og det som er foran: kjølvannet peker hjem, og ryggen peker frem. Ute er ikke det samme som borte.
7. **Flowplan:** `Chorus: H=8 (krok 8/8/7/7, avslutning 7/7) · Verse 1: A=10 (linje 1–4), B=12 (linje 5–8) · Verse 2: B=12 (linje 1–4), A=10 (linje 5–8) · Bridge: C=7 (7/7/8/8)`. Flowskiftet kommer midt i begge versene, men i motsatt rekkefølge i vers 2.
8. **Rimskjema:** Chorus AABB AABB CC · Verse 1 AABBCCDD · Verse 2 AABBCCDD · Bridge AABB.
9. **Rimord til «tilbake»:** Slått opp med `rim-bm tilbake --vanlige`: svake, smake, kake, bake, stake. Jeg valgte *svake* (multi). Til *hjem* ga oppslaget frem, fem, glem og klem; jeg valgte *frem*. Egne usjekkede forslag ble ikke brukt.

Favorittsjekk: Kroken er en påstand som tåler å stå alene. Vers 1 har sted (Havna, Karljohansvern), gjenstander (rekka, mobilen) og handling (sender bilde, skriver «vi ses»). Vers 2 flytter både sted og beslutning: midtfjords, Moss og retur. Refrenget har kortere linjer (7–8) enn versene (10–12).

## Krokverksted

Femten kandidater er kjørt gjennom `rim-bm --krok` i én kjøring. Vinklene var påstand, ordre, spørsmål, tall/klokkeslett, bilde, vri og direkte tale. Verktøyet fant ingen klisjeer og ingen tidligere bruk. «Ferja tar meg ut, ferja tar meg hjem» (10) falt på lengden. «Hold plassen min, Horten» ga 0 rene rim på «Horten». Noen var bare stemning («Lysa på HÅN blir små»), og noen var ikke klare nok («Billett én vei, men jeg veit»).

- **Valgt: «Ferja går alltid tilbake»** · 8 stavelser · «ake» · multi · 162 rene rim (37 vanlige). Det er en påstand om en fysisk ting som samtidig svarer på hele premisset. Den åpne lange a-en i *tilbake* holder tonen. Merk at «Jeg kommer alltid tilbake» står i tre eldre suno-tekster. Her er subjektet ferja og bildet nytt, men ordene «alltid tilbake» går igjen.
- **Reserve 1: «Kjølvannet peker rett hjem»** · 7 · «em» · 737 rene rim. Sterkt bilde, men det er stemning uten et valg, så det ble krokens tredje linje i stedet.
- **Reserve 2: «Horten blir mindre bak meg»** · 7 · «æi» · 289 rene rim. Den er briefen ordrett, men står for passivt alene. Den ble omskrevet til avslutningslinja «Horten blir mindre i natt».

## Pass to: refreng

```text
[Chorus]
Ferja går alltid tilbake (ah)          8
Lysa på Havna blir svake (svake)       8
Kjølvannet peker rett hjem (yeah)      7
Og ryggen min peker frem (mmm)         7
Ferja går alltid tilbake (ah)          8
Lysa på Havna blir svake (svake)       8
Kjølvannet peker rett hjem (yeah)      7
Og ryggen min peker frem (mmm)         7
Horten blir mindre i natt (ooh)        7
Men den er ikke forlatt (nei)          7
```

## Pass tre: ferdig tekst (klar til å limes inn i Suno)

```text
[Intro]
Hoggorm (yeah)
Sommernatt på Bastø (shh)

[Chorus]
Ferja går alltid tilbake (ah)
Lysa på Havna blir svake (svake)
Kjølvannet peker rett hjem (yeah)
Og ryggen min peker frem (mmm)
Ferja går alltid tilbake (ah)
Lysa på Havna blir svake (svake)
Kjølvannet peker rett hjem (yeah)
Og ryggen min peker frem (mmm)
Horten blir mindre i natt (ooh)
Men den er ikke forlatt (nei)

[Verse 1]
Hetta oppe, hendene på rekka (ah)
Mobilen vibrerer, ikke sjekka (nei)
Klokka er to, og himmelen er blå (yeah)
Karljohansvern synker ned i det grå (grå)
Gutta spør «hvor er du?», jeg sender et bilde (ah)
Byen ligger der bak oss, liten og stille (shh)
Jeg skriver «vi ses», ikke «ha det», det er sant (yeah)
Horten holder igjen en bit av meg som pant (pant)

[Chorus]
Ferja går alltid tilbake (ah)
Lysa på Havna blir svake (svake)
Kjølvannet peker rett hjem (yeah)
Og ryggen min peker frem (mmm)
Ferja går alltid tilbake (ah)
Lysa på Havna blir svake (svake)
Kjølvannet peker rett hjem (yeah)
Og ryggen min peker frem (mmm)
Horten blir mindre i natt (ooh)
Men den er ikke forlatt (nei)

[Verse 2]
Midt på fjorden møter vi den andre båten (ah)
Den går hjem til Horten, det er hele låten (låten)
Sjekker returen før vi legger til i Moss (yeah)
Jeg velger når jeg snur, jeg er min egen boss (skrr)
Rampa går ned og sola kommer opp (ah)
Første steg på land er bare et stopp (stopp)
Si det til HÅN: ute, ikke borte (yeah)
For alle sommernetter er korte (mmm)

[Bridge]
Horten, la lyset stå på (ah)
Jeg ser deg fra brygga nå (nå)
Sommernatta blir aldri svart (shh)
Og jeg er hjemme igjen snart (snart)

[Chorus]
Ferja går alltid tilbake (ah)
Lysa på Havna blir svake (svake)
Kjølvannet peker rett hjem (yeah)
Og ryggen min peker frem (mmm)
Ferja går alltid tilbake (ah)
Lysa på Havna blir svake (svake)
Kjølvannet peker rett hjem (yeah)
Og ryggen min peker frem (mmm)
Horten blir mindre i natt (ooh)
Men den er ikke forlatt (nei)

[Outro]
Ferja går alltid tilbake (tilbake)
Hoggorm (shh)
```

**Suno-stilprompt:**

```text
Melodic UK drill, atmospheric trap, 140 BPM half-time bounce, sliding 808 bass, syncopated drill hi-hats, hard snare, airy synth pad, soft melodic piano loop, distant ferry horn texture, summer night mood, sung hook with light autotune, rapped verses, close dry vocal mix
```

**Exclude:**

```text
acoustic guitar, country, rock drums, choir, spoken word
```

Innstillinger: Vocal Gender `—` (egen Voice), Max Mode på, Audio Influence rundt 75.

## Stavelser

Talt ut fra planlagt uttale. `rim-bm --tekst` ga de samme tallene. Ad-libs er holdt utenfor tellingen.

- Intro — 2 6
- Chorus — H=8: 8 8 7 7 | 8 8 7 7 | 7 7
- Verse 1 — A=10: 10 10 10 10 · B=12: 12 12 12 12
- Verse 2 — B=12: 12 12 12 12 · A=10: 10 10 10 10
- Bridge — C=7: 7 7 8 8
- Outro — 8 2
- Ad-libs: én på hver linje. Det er ekko av siste ord på 13 av 54 linjer (svake seks ganger, pluss grå, pant, låten, stopp, nå, snart og tilbake). Det er omtrent én av fire, litt over profilens cirka én av fem. Ta bort ekkoet «(svake)» i refrenget hvis det blir for mye.

## Rimlogg

Alle parene er sjekket med `rim-bm --par` og `--tekst`.

- tilbake / svake — rim-bm · multi (krok)
- hjem / frem · natt / forlatt — rim-bm (krok og avslutning)
- rekka / sjekka · bilde / stille — rim-bm · multi (V1). blå / grå · sant / pant — rim-bm (V1)
- båten / låten · borte / korte — rim-bm · multi (V2). opp / stopp — rim-bm (V2)
- Moss / boss — rim-bm · no/en (*boss* uttalt «båss»)
- på / nå · svart / snart — rim-bm (bro). Innrim: *stå / på* i «Horten, la lyset stå på»
- Multi i hver blokk på fire bars: rekka/sjekka, bilde/stille, båten/låten, borte/korte
- `--sjekk --profil hoggorm`: ingen funn. Eneste varsel gjaldt flere uttaler av «min», som ikke står i rimposisjon.

## Uttale

- **HÅN:** Skal uttales som ordet «hån». Suno kan bokstavere det som H-Å-N.
- **Karljohansvern:** Lang sammensetning i vers 1, linje 4. Følg med på om trykket havner på «-vern».
- **Kjølvannet:** kj-lyden kommer først i kroklinja og kan bli sunget som «kjøl-» med hard k.
- **Bastø:** Verktøyet anslår trykk på andre stavelse, men lokal uttale er BAS-tø. Ordet står ikke i rimposisjon.
- **hvor** (vers 1, linje 5): hv- skal være stum h.

## Svakest

«…det er sant» i vers 1, linje 7 er mest en rimstøtte for *pant*. Linja kan kuttes til «Jeg skriver «vi ses», ikke «ha det»» hvis den får plass til å puste, men da må vers 1, linje 8 få et nytt rimpar.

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
