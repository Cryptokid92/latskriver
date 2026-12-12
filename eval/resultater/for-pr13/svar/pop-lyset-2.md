**Rim: rim-bm** (rim-bm 2.8.0, `rim-bm sol` fungerte. Fant ingen `tekststudie.md`, `spilleliste.md` eller `studier/` i arbeidsmappa, og ingen utfylte lyttelogger i `tekster/`.)

## Pass én: konsept

1. **Premiss:** Hun forteller selv og snakker til ham. Det er kveld, og han er ikke hjemme. Hun pakker, vasker koppen hans og slipper nøkkelen i et glass. Ved bryteren lar hun lampa stå på, slik han alltid har bedt om. I vers to sitter hun på nattbussen. Hun ser for seg at han kommer hjem, ser lyset fra gata og tror hun er der. Telefonen ringer, og hun snur den med skjermen ned.
2. **Sjangerprofil:** sunget mørk pop, kvinnelig alt, nitti BPM.
3. **Form:** en variant av form A uten pre-refreng og bro, fordi bestillingen sa to vers og sunget refreng. Rekkefølgen er Verse 1 (8) → Chorus (8) → Verse 2 (8) → Chorus (8) → Outro (2). Det gir seksten verslinjer.
4. **Tittel og krok:** *Jeg lar lyset stå*, med svarlinja «du får slukke det selv».
5. **Adresse:** jeg til et bestemt du.
6. **Kontrast:** vane og brudd. Lyset er det samme som i fire år, men nå betyr det at hun har gått, ikke at hun venter.
7. **Flowplan:** `Verse 1: A=8 (linje 1–4), B=9 (linje 5–8) · Chorus: C=6 · Verse 2: A=8 (linje 1–4), B=9 (linje 5–8) · Outro: C=6`
8. **Rimskjema:** begge versene har ABCB DEFE. Refrenget har ABCC ABCC.
9. **Rimord til kroken, slått opp i rim-bm:** *selv* → kveld, smell, gjeld, hotell · *stå* → gå, nå, på, blå

## Krokvalg

Jeg skrev fjorten kandidater fra flere vinkler (påstand, ordre, spørsmål, klokkeslett, bilde og vri på et kjent uttrykk) og kjørte dem gjennom `rim-bm --krok`. Ingen ble flagget som klisjé eller brukt før.

- **Valgt:** «Jeg lar lyset stå» (5, «å», 435 rene rim) sammen med «du får slukke det selv» (6, «ell», 860 rene rim). Den første er handlingen fra bestillingen med åpen å-vokal til den lange tonen. Den andre er en ordre til ham, og det er den som gir kroken holdning.
- **Reserve 1:** «Lyset står, men jeg går» (6). Den tapte fordi den bare gjentar premisset uten et du eller en følge, og står/går er et forutsigbart rim.
- **Reserve 2:** «Lys i gangen, ingen hjemme» (8, multi). Den tapte fordi bildet er sterkt, men står stille uten et valg. Det er også en stavelse lenger enn de andre. Tanken fikk plass i vers to i stedet: han ser lyset og tror hun er der.

## Pass to: refreng

```text
[Chorus]
Jeg lar lyset stå            5
som du ba meg om før         6
du får slukke det selv       6
når du kommer i kveld        6
Jeg lar lyset stå            5
det er det siste jeg gjør    7
du får slukke det selv       6
og jeg går uten smell        6
```

## Pass tre: ferdig tekst

```text
[Verse 1]
Kofferten står klar i gangen
og koppen din er satt på plass
Jeg tar nøkkelen fra kroken
og slipper den ned i et glass
Jeg har fingeren på bryteren
slik jeg har gjort det i fire år
men i dag lar jeg hånda synke
tar jakka over armen og går

[Chorus]
Jeg lar lyset stå
som du ba meg om før
du får slukke det selv
når du kommer i kveld
Jeg lar lyset stå
det er det siste jeg gjør
du får slukke det selv
og jeg går uten smell

[Verse 2]
Nattbussen går over brua
og vinduet vårt blir en prikk
Snart svinger du inn i gata
ser opp og tror ikke jeg gikk
Telefonen lyser i fanget
så blinker navnet ditt en gang til
Og jeg legger den med skjermen ned
la den ringe så lenge du vil

[Chorus]
Jeg lar lyset stå
som du ba meg om før
du får slukke det selv
når du kommer i kveld
Jeg lar lyset stå
det er det siste jeg gjør
du får slukke det selv
og jeg går uten smell

[Outro]
Jeg lar lyset stå
du får slukke det selv
```

## Stavelser

- Verse 1 — A=8: 8 8 8 8 · B=9: 9 9 9 9
- Chorus — C=6: 5 6 6 6 5 7 6 6
- Verse 2 — A=8: 8 8 8 8 · B=9: 9 9 9 9
- Chorus — C=6: 5 6 6 6 5 7 6 6
- Outro — C=6: 5 6

I refrenget avviker bare tittellinja (5) og «det er det siste jeg gjør» (7), med én stavelse hver. Jeg kontrollerte med `rim-bm --tekst --sjekk --profil sang` på en kopi med flowmerker, og den ga ingen funn.

## Rimlogg

- Vers: plass / glass · år / går · prikk / gikk · til / vil (alle rim-bm-treff)
- Refreng: før / gjør (rim-bm-treff) · selv / kveld og selv / smell (rim-bm-treff, rimer på lyd men ikke på skrift: «sell» / «kvell» / «smell»)
- Assonans, ikke rim: gata / fanget, 67 % (middels). Det er ikke tilsiktet og fyller ikke rimskjemaet.
- Krokens gjentakelse av «Jeg lar lyset stå» og «du får slukke det selv» regnes som gjentakelse, ikke som nye rimpar.

## Uttale

- **selv** skal være «sell» og **kveld** skal være «kvell» med stum d. Rimet i refrenget faller hvis v-en eller d-en synges.
- **gjør** skal være «jør».
- **jeg** forventes som «jæi».
- **din** i «koppen din» har en kort og en lang variant. `--tekst` advarte om at ordet kan uttales på to måter. Det står ikke i rimposisjon, så det påvirker ikke rimet.

## Svakest

Vers to, linje fire, «ser opp og tror ikke jeg gikk», er litt stiv i munnen, fordi tidsformen hopper fra *svinger* til *gikk*. Hvis den skurrer når den synges, kan du bytte til «ser opp og tror at jeg er der», men da må rimet i linje to skrives om. Outroen kan også kuttes helt hvis låta blir lang nok uten.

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
