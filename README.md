# Låtskriver

Norsk låtskriverprompt og rimverktøy for bokmål.

- Bruk [Låtskriver.md](Låtskriver.md) som instruksjon til en språkmodell.
- Se [dicts/README.md](dicts/README.md) for Python-verktøyet og kontrollprofiler.
- Se [eval/README.md](eval/README.md) for å måle om en endring gjør tekstene bedre.
- Se [AGENTS.md](AGENTS.md) for beslutninger, verifikasjon og videre arbeid.

Krever Python 3.10 eller nyere:

```bash
python3 dicts/rim-bm kald --vanlige -n 12
python3 dicts/rim-bm --tekst lat.txt --sjekk --profil sang
python3 dicts/rim-bm --tekst lat.txt --sjekk --streng --profil rap   # port: rim og innhold, ja/nei
python3 dicts/rim-bm --krok "Jeg retter én feil om gangen" "Hodet er klart, jeg tar min fart"
```

Profiler: `sang`, `rap`, `hoggorm` (standard). Private låter og referanser følger
ikke med. Rim og stavelser er tekstbaserte anslag, ikke en lydtest.

Raskest fra 2.9: i Claude Code, be om en rap- eller Hoggorm-låt med ferdigheten
[skriv-lat](.claude/skills/skriv-lat/SKILL.md). Claude skriver, kjører rimporten
og retter selv til den er grønn, og lagrer teksten i `tekster/utkast/`. Sang, bare refreng og omskriving går rett
etter `Låtskriver.md`, med porten bare som informasjon (se blindtesten i `eval/resultater/`).

Arbeidsflyt fra 2.7: kroken velges i et krokverksted med `rim-bm --krok`, og
låter som er klare for Suno, får en lyttelogg fra [maler/lyttelogg.md](maler/lyttelogg.md).
Første versjon har rene seksjonsmerker som `[Verse 1]`; beskrivelser legges til etter lytting.
Et lokalt Hoggorm-arkiv i `artists/Hoggorm/studio/` brukes automatisk i
Hoggorm-profilen. Mappa er ignorert av git og skal ikke committes.

Testene kjøres fra prosjektroten med
`python3 -m unittest discover -s dicts/tester -v`.
[CI-oppsettet](.github/workflows/tests.yml) kjører samme suite på Python 3.10 og 3.14.

Datakilder og deres lisenser står i [datadokumentasjonen](dicts/README.md#data-og-kreditering).
Det er foreløpig ikke valgt en egen lisens for koden og promptene.

## Prøv Låtduell i Claude Code

```text
/latduell Mørk pop, kvinnelig alt, nitti BPM. Hun lar lyset stå og går.
```

[Arbeidsflyten](.claude/skills/latduell/SKILL.md) utvikler fem konsepter.
Tre separate skriveagenter får hvert sitt konsept og skriver fire verslinjer
og et refreng. En fjerde agent ser kun bestillingen og de anonyme skissene.
Legg til «jeg vil velge selv» for å få A/B/C og velge tre linjer inkludert kroken.
Disse skal stå ordrett i den ferdige låta. Dette krever flere modellkall enn
vanlig skriving. Eksperimentet endrer ikke standardflyten.

Du kan også bruke Python alene med tre egne tekstfiler. Hver må inneholde
[Verse 1], fire linjer, [Chorus] og refrengtekst. Sett merkene på egne linjer.

```bash
python3 eval/latduell.py .latduell/demo blind en.txt to.txt tre.txt
python3 eval/latduell.py .latduell/demo vis
python3 eval/latduell.py .latduell/demo velg B 1 3 5
python3 eval/latduell.py .latduell/demo sjekk ferdig.txt
```

Bruk en ny mappe per runde. Python stokker og nummererer skissene, lagrer
valget og gir feilkode hvis en valgt linje mangler i ren sangtekst. Kontrollen
ser etter minst én forekomst uansett plassering. Python skriver ingen tekst
og bedømmer ikke kvaliteten. Mappa .latduell/ er ignorert av Git.

## Studio med melodiskisser og lytting

I Claude Code kan du prøve

```text
/studio Hoggorm, 100 BPM. Han skryter av at hele byen kjenner ham. Så kommer regninga.
```

[Studio](.claude/skills/studio/SKILL.md) utvider Låtduell med sceneplan,
energikurve, 30 kroker, 30 punchlines for rap, tekstkritikk og tre melodivarianter.
Agentene gjør det kreative arbeidet. Det krever flere modellkall og tilgang
til underagenter. Python lager enkle sinustoner og behandler lyd lokalt.
Ingen automatisk Suno-integrasjon. Du kan prøve melodiverktøyet alene:

```bash
python3 eval/studio.py melodi 100 '60 62 64 - . 62 60 - 67 - 65 64 62 - . .' motiv.wav
```

Hvert felt er en åttendedel. Bruk MIDI-tonenummer 36–96, punktum for pause
og bindestrek for å holde forrige tone. 60 er midtre C. Velg en ny fil per variant.

Etter at du har lyttet, bruk FFmpeg på PATH og NumPy i Python-miljøet.
Oppgi ren tekst med seksjonsmerker og en unik ID per versjon.

```bash
python3 eval/studio.py lytt Hoggorm havna-v1 havna.mp3 havna.txt favoritt "Pausen før siste linje sitter"
python3 eval/studio.py lytt Hoggorm havna-v2 havna2.wav havna.txt forkastet "For tett refreng"
python3 eval/studio.py profil Hoggorm
```

Under .studio/ARTIST/ ligger brukerens godkjente univers.md og lytting/ med
én JSON-fil per vurdering. Git ignorerer mappa. Lyd og tekst kopieres ikke.
Bruk profilnavnene sang eller rap hvis du ikke har valgt artist. Profilen
viser gruppemedianer og notater. Flere versjoner av samme låt teller hver
for seg. Små forskjeller kan skyldes tilfeldigheter eller produksjonen.

Analysen bruker de første ti minuttene av miksen. Energi er gjennomsnittlig
RMS i åtte like tidsrom relativt til sterkeste 20 ms. Lavt nivå er andelen
vinduer under 5 % av toppen. BPM er et grovt anslag fra gjentatte
nivåøkninger og kan treffe halv eller dobbel puls. Tonespennet måler
10.–90. persentil av anslåtte periodiske toner i hele miksen. Instrumenter
kan dominere. Manglende anslag holdes utenfor medianen. Linjer før hook
telles i teksten, uten tidsjustering mot lyd. Bare lytteren vurderer uttale
og hva som sitter igjen.

## Lokal webapp

Kjør `python3 web/server.py` fra prosjektroten og åpne
[Studio på denne maskinen](http://127.0.0.1:8765). Avslutt med Ctrl+C.
Sett STUDIO_PORT hvis porten er opptatt. Bruk en moderne nettleser med
Ogg Opus. For lydimport trenger du NumPy og FFmpeg med libopus.

1. Under **Skriv låt** lagrer du tekstversjoner og sjekker rim og stavelser.
   Marker en frase og velg «Til gullinjer». Uttaleordboka lager en separat
   fremføringskopi uten å endre originalen. **Låtduell** stokker tre innlimte
   skisser og sender vinneren til redigering. Bruk /latduell for agentene
   og kontroll av låste linjer.
2. **Melodiverksted** lager WAV-filer. **Lydbibliotek** importerer egne
   lydfiler på minst 1 sekund og inntil 100 MiB, maks de første 10 minuttene. Velg
   artist, stil og eventuell lagret tekst før import. Hele utvalget får samme
   metadata. Behold originalene. Appen lagrer bare avspillingskopier med
   FFmpeg loudnorm mot −16 LUFS. Ulike mikser kan fortsatt oppleves ulikt.
3. I **Blindtest** velger du to klipp og stemmer etter å ha hørt begge.
   Navnene skjules, men forskjeller i lengde kan røpe klippet. For
   hukommelsestest bruker du tre egne refrengklipp med koblede tekster.
   Bli i visningen i fem minutter og sammenlign det du husker med tekstene
   i **Smaksanalyse**. Du vurderer treffene selv.
4. **Artist-DNA** kombinerer egne artistnotater, favorittstiler og to
   klipp til en bestilling du kan kopiere til Claude Code. Les gjennom før
   deling. Appen kaller ingen språkmodell eller Suno-tjeneste. **Album**
   lagrer sporlisten som redigerbar tekst.

Prosjekt, stemmer og lydkopier lagres i .studio/web/ utenfor Git. Ta kopi av
hele mappa for sikkerhetskopi. Appen bruker egen prosjektfil, adskilt fra
kommandolinjens lytteprofiler. Prosjektfilen kan være opptil 8 MiB utenom lyd.
Kjør kun lokalt på en maskin du stoler på. Andre lokale prosesser kan nå
serveren uten passord. Ikke videresend porten.
