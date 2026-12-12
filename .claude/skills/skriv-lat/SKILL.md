---
name: skriv-lat
description: Skriv en hel norsk rap- eller Hoggorm-låt fra en kort brief i dette repoet. Claude skriver, kjører rim-bm --sjekk --streng og retter selv til rimporten er grønn, og leverer bare ferdig tekst klar for Suno. Ikke for sang/pop, bare refreng eller omskriving.
---

# Skriv låt: brief → ferdig tekst, uten mellomrunder

Brukeren sender en kort brief (tema, sjanger, stemning, vokal, eventuelt profil og lengde).
Du gjør hele jobben i repoet og leverer bare resultatet. Ingen API-nøkkel; alt kjører her.
Svar på norsk bokmål.

## 0. Forberedelse (én gang per økt)

- Les `Låtskriver.md` under streken. Den er fasiten for håndverk, form, rimtyper og profiler.
  Er briefen til Hoggorm, gjelder Hoggorm-profilen nederst i fila.
- Les `fornoyd/`, `ad-libs.md` og `style-bank.md` hvis de finnes, og lytteloggene nederst i de
  siste låtfilene i `tekster/`. Si kort hvilke som mangler. Ikke kopier formuleringer derfra.
- `python3 dicts/rim-bm --versjon` skal vise 2.11.0 eller nyere.

Profil: `hoggorm` når briefen sier Hoggorm, `rap` for rap/drill.

**Bare hele låter i rap og Hoggorm.** Blindtesten i desember 2026 (`eval/resultater/`) viste at
løkka hjelper der (8 av 12 par), men gjør sang, blandet, bare refreng og omskriving dårligere
(1 av 8): porten og bildekravet presser inn for mange ting per linje, og linjene blir tunge å synge.
Gjelder briefen sang/pop/ballade, en blandet låt med sunget refreng, bare et refreng eller en
omskriving, følg i stedet `Låtskriver.md` direkte (tre pass eller omskrivingsreglene), kjør
`rim-bm --tekst ... --sjekk --profil sang` uten `--streng` som informasjon, og hopp over steg 2–4 her.
Enkle, syngbare linjer går foran en grønn port i sang.

## 1. Plan (internt, ikke lever den)

Bestem form, seksjoner, linjetall, flowblokker med stavelsesmål og rimskjema per seksjon,
etter `Låtskriver.md`. Spør bare hvis tema eller sjanger mangler og ikke kan utledes.

## 2. Krok

Skriv ti til femten kandidater fra minst fire vinkler og kjør dem i én kjøring:

```bash
python3 dicts/rim-bm --krok "kandidat" "kandidat" ... --profil PROFIL
```

Stryk brukte, klisjeer og kandidater utenfor fem–ni stavelser. Velg én og to reserver.

## 3. Skriv kontrollkopien

Skriv hele låta til `tekster/utkast/<tittel-med-bindestrek>.kontroll.txt`, med rene
seksjonsmerker og merker på egne linjer:

- `{flow A 10}` før hver flowblokk (navn og stavelsesmål).
- `{rim AABB}` før linjer som skal følge et rimskjema. Skjemaet gjentas over linjene til neste
  rimmerke eller seksjon. `X` eller `-` er en fri linje. Gi kroken/refrenget et rimmerke også;
  uten merke sjekkes bare vers og `[Rap]` (linje to og fire i hver firergruppe må rime rent).

## 4. Port: sjekk og rett, høyst tre runder

```bash
python3 dicts/rim-bm --tekst tekster/utkast/<navn>.kontroll.txt --sjekk --streng --profil PROFIL
```

Returkode 0 og `Port (...): GODKJENT` betyr ferdig. Ved `IKKE GODKJENT`:

- Rett hver `[rim]`-feil. Forslagene er rene rim på partnerordet; bruk et forslag bare når det
  passer scenen. Ellers skriv om linja, eller bytt begge sluttordene. Mening og naturlig
  ordstilling går foran rimet.
- `trykklett småord bærer rimet` betyr at et ord som «det» eller «som» står i rimposisjon.
  Flytt et innholdsord til slutten.
- `[flow]`: linja avviker mer enn én stavelse fra blokka. Kutt eller legg til innhold, ikke fyllord.
- `[fyll]`: halen på slutten («det er ikke stresset», «den er på fall») bærer bare rimet.
  Skriv en linje der noe skjer eller noe vises, og la rimordet komme ut av det.
- `[rimord]`: rimet er gratis (betalt/talt, eller partnerordet står igjen inne i linja).
  Finn et ord som rimer uten å være samme ord.
- `[bilder]`: verset har for få ting å se. Bytt forklaringer og følelsesord med konkrete
  ting, steder og handlinger fra scenen.
- `[refreng]`, `[avkorting]`, `[klisjé]`, `[rimmerke]`: rett som meldingen sier.
- Les også advarslene under «Sjekk:». De stopper ikke porten, men skal vurderes:
  `[gjentatt]` (samme ord tre ganger i et vers), `[omskriving]` og `[likt bilde]` (nabolinja sier
  det samme), `[hale]`, `[fyllfrase]`, `[abstrakt]`, gjenbruk og uttale. I Hoggorm også smaken fra
  favorittene: `[pronomen]` (start flere linjer med handlingen), `[tall]` (minst ett tall i versene)
  og `[ad-libs]` (for mange ekko av siste ord). Se «Smak fra favorittene» i `Låtskriver.md`. Hvert vers skal bringe
  noe nytt: ny handling, nytt sted eller ny detalj, ikke samme scene fortalt på nytt.

Kjør porten igjen etter hver runde. Er den fortsatt rød etter tre runder, lever likevel og list
de gjenstående feilene ærlig. Aldri påstå at porten er grønn uten at den er kjørt.

## 5. Lagre ferdig tekst

Lag den rene teksten uten merker:

```bash
grep -v '^[[:space:]]*{' tekster/utkast/<navn>.kontroll.txt > /tmp/ren.txt
```

Skriv `tekster/utkast/<navn>.md` i samme format som `tekster/strofe-klar/`:
tittel, `<!-- status: klar -->`, `<!-- stil: ... -->` (engelsk stilprompt, ingen artistnavn),
`<!-- unnga: ... -->`, deretter den rene teksten, og til slutt malen fra `maler/lyttelogg.md`
med tomme versjonsblokker. Behold kontrollkopien ved siden av. Ikke commit uten at brukeren ber om det.

## 6. Lever kort

1. Tittel og krok, pluss to reserver med én linje hver om hvorfor de tapte.
2. Den rene teksten i én kodeblokk, klar til å lime inn i Suno. Hele hooken skrevet ut hver gang.
3. Stilprompt og ekskluderingsliste i hver sin kodeblokk.
4. Én rapportlinje: `Port: GODKJENT · rene rim 14/14 (100 %) · bilder 30/32 · flow A=10, B=12 · 2 runder`
   (tallene fra siste kjøring).
5. «Svakest»: én konkret svakhet.

Vil brukeren se arbeidet («vis arbeidet», «full logg»), lever i stedet hele leveransen fra
`Låtskriver.md` (pass én til tre, rimlogg, uttale).

Porten er et gulv for håndverket, ikke en dom over låta. Lytting i Suno avgjør, og lytteloggen
fylles bare etter faktisk lytting.
