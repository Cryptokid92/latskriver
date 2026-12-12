# Notat til videre agenter

## Hensikt og prioritering
Brukeren har godkjent forbedringene fra kodegjennomgangen. Første runde retter
kontrollfeil før nye kreative funksjoner: refrenglengde, pre-refreng,
kontrollprofiler og avgrenset omskriving med låste linjer.

## Beslutninger
- `--profil sang|rap|hoggorm` velger kontrollregler. Hoggorm er standard for
  bakoverkompatibilitet. Sang krever ikke rapmerker; bare Hoggorm bruker det
  implisitte favorittarkivet og ad-lib-sammenligningen. Eksplisitt --fasit virker
  i alle profiler. Merkeregelen er felles fra 2.7.0: rene merker først,
  beskrivelser etter lytting.
- Pre-Chorus/Pre-refreng er egen seksjon, ikke et refreng som må være identisk
  med Chorus. Refrengkontroll sjekker nå også linjeantall.
- Kontroll av refreng sammenligner fortsatt normalisert hovedtekst. Låste
  linjer i omskrivingsarbeidsflyten skal derimot beholdes ordrett. Låsing er en
  promptregel, ikke en implementert automatisk redigeringsmotor.
- Private referansefiler er valgfrie innganger. Ikke finn opp innhold eller
  påstå gjenbrukskontroll mot filer som ikke er tilgjengelige.
- I 2.6.1 hoppes en referanse bare over ved identisk normalisert hovedtekst
  i samme linjerekkefølge. Delvis overlapp, også fra tidligere versjoner av
  samme låt, varsles som gjenbruk og må vurderes.
- Tomme, navngitte seksjoner beholdes; refreng uten hovedtekst varsles.
  Rimloggen i `--tekst` bruker første uttalevariant, som linjeanalysen.
  `--par` undersøker fortsatt alle varianter.
- Søke-JSON beholder eksisterende felt og legger til `sokemodus`.
  Assonanssøk har `assonans_score` per returnert kandidat (0–1).
- Prompten utjevner bare stavelser mellom linjer som deler flow eller melodi.
  Automatisk flowblokkkontroll er fortsatt ikke implementert.
- I 2.6.2 inkluderer cachen skriptets innholdshash og absolutte datastier.
  Fullsuite-testene bruker en egen midlertidig cache, ikke brukercachen.
- Apostrofer i tekst/CLI-ord er ikke trykkmerker; trykknotasjonen er for
  lydformer i uttalefilene. Pre-Hook og post-refreng er egne seksjonstyper,
  også med tankestrek. Rapmerking krever ordet `rap`, ikke delstrengen i `trap`.
- Ekkokontroll går via pre-refreng. Vers sammenlignes mot første refreng,
  eller det følgende refrenget hvis det første er tomt. Pre-refreng varsles
  ved en hel normalisert kroklinje; delvis sitat og bilder vurderes manuelt.
  Stavelsessammenligning bruker første vers med hovedtekst.
- Markdown-referanser behandles per kodeblokk. Bare en identisk blokk
  hoppes over; andre blokker i samme fil sammenlignes fortsatt.
- `HÅN` er et eksplisitt unntak fra bokstaveringsvarsel bare i Hoggorm.
  Egne ord gir ikke generelt fritak. Felles stemmeregler er beholdt.
- `--profil` og `--fasit` krever `--sjekk` (som krever `--tekst`) eller
  `--krok`. Uleselig tekst og ugyldige flagg avvises før indeksen lastes.
- 2.7.0 innfører krokverkstedet: `--krok` vurderer kandidater side om side
  (stavelser, sluttrim, rimtall, multi, klisjé, brukt før). «Brukt før» følger
  samme arkivregel som `--sjekk` og er ordrett etter normalisering; omskrevne
  kroker og gjenbrukte bilder må vurderes manuelt. Prompten krever ti til
  femten kandidater og leverer valgt krok med to reserver.
- Lyttelogg er en promptregel og en mal (`maler/lyttelogg.md`), ikke kode.
  Den fylles bare etter faktisk lytting. Malen har bevisst ingen kodeblokker,
  så den ikke blandes inn i gjenbrukssjekken når den ligger i en låtfil.
- Brukerens Hoggorm-arkiv (PDF levert 2026-11-06) er gjenskapt lokalt i
  `artists/Hoggorm/studio/` (47 filer) og ignorert av git. Blanklinjer gikk tapt
  i PDF-en; brutte seksjonsmerker og stilprompter er satt sammen igjen.
  Originalfilene er fortsatt kilden. Ikke commit arkivet uten eierens beskjed.
- Arkivet viser gjentatte grep: «Hodet er klart, jeg tar min fart» er
  refrenglinje i åtte låter, klart/fart står i sytten filer, og broen
  «Ikke … (nah) / Ikke … (ey)» i sju. Dette er lagt inn i Hoggorm-profilens
  variasjonsregel.
- Eierbeslutning 2026-11-06: første versjon av en låt har rene seksjonsmerker
  (`[Verse 1]`, `[Chorus]`). Beskrivelser som rap, falsett, harmonier eller sax
  legges til etter lytting, én om gangen, og føres i lytteloggen. Favorittene i
  `fornoyd/` brukte slike beskrivelser; de er ikke lenger forbudt, men heller
  ikke standard. Rapkravet i rap/Hoggorm gjelder bare beskrevne versmerker, og
  merkevarsler for stemme, instrumenter og produksjon er påminnelser.
- Flowblokker (2.8.0, portert fra PR #6) er eksplisitte: `{flow A 10}` på egen
  linje i en kontrollkopi. Samme navn = samme flow på tvers av seksjoner.
  Merkene skal ikke med i pass tre eller Suno-teksten. Med flowmerker erstatter
  flowsjekken vers-mot-vers-sjekken; uten merker er gammel oppførsel beholdt.
  Avviksgrensen er bevisst fortsatt ±3 (`FLOW_AVVIK`) mens prompten krever
  høyst én. PR #6 er erstattet av denne porten.
- Rimport (2.9.0, Nikolais valg 2026-12-11: «rimport + skrive-løkke»):
  `--sjekk --streng` er ja/nei med returkode 1. `{rim AABB}` i kontrollkopien
  setter rimkravene; uten merke kreves rent rim på linje to og fire i hver
  firergruppe i vers og `[Rap]`. Rap/Hoggorm godtar ikke skjevt rim eller
  assonans i rimposisjon; sang godtar skjevt med advarsel. Trykklette småord
  i rimposisjon stopper porten. Med `--streng` er flowgrensen én; uten er den
  fortsatt tre. Målingen før endringen: 27 % av verslinjene i `strofe-klar` og
  `strofe-brukt` hadde ingen ren rimpartner.
- Innholdssjekk (2.10.0, Nikolai godtok anbefalingen 2026-12-11): `--sjekk` melder
  fyllhaler, gratisrim, gjentakelser, omskriving og bildeandel i vers og `[Rap]`.
  Porten stopper bare på det som er presist nok: `fyll` (hale med fyllord),
  `rimord` (forledd eller rimordet gjentatt i linja) og `bilder` (vers på minst
  åtte linjer der under halvparten har noe konkret). Resten er advarsler.
  Kalibrert mot «Øverste plassen» og 21 låter i `tekster/`; se `dicts/ENDRINGER.md`.
  Ingen API eller språkmodell: substantiv kjennes igjen ved bøyning i ordbanken.
  At et vers forteller samme handling med andre ord fanges ikke.
- Smaksregler (2.11.0, Nikolai godtok anbefalingen 2026-12-11): utledet fra de fire
  låtene i den private `fornoyd/` og sammenlignet med 32 tekster i `tekster/`. Ligger
  i Hoggorm-profilen i `Låtskriver.md` som grep, ikke innhold. Ingen låter, sitater,
  titler eller bilder fra favorittene i repoet (beslutning fra PR #7). Tre målbare trekk
  er advarsler i Hoggorm-profilen (`pronomen`, `tall`, `ad-libs`), kalibrert slik at
  ingen favoritt får funn. Ingen favoritt består `--streng` på rim (15–67 % rene);
  porten er bevisst ikke løsnet.
- Før/etter-måling (2026-12-12, PR 16): Låtskriver fra 0933178 mot `skriv-lat` på main, 10 briefer
  × 2, hver tekst i en fersk økt, Nikolais blindtest. Samlet før 11, etter 9. Hoggorm og rap: etter
  8 av 12. Sang, blandet, bare refreng og omskriving: før 7 av 8; løkka gjorde linjene tunge.
  Derfor gjelder `skriv-lat` og grønn port bare hele låter i rap og Hoggorm; i sang er porten info.
- Ferdigheten `.claude/skills/skriv-lat/` kjører skriv → port → rett (høyst
  tre runder) i Claude Code, uten API-nøkkel, og lagrer i `tekster/utkast/`.

## Verifikasjon og miljøbegrensninger
Kjør fra prosjektroten:
`python3 -m unittest discover -s dicts/tester -p test_v26.py -v`
og for reviewrettelsene:
`python3 -m unittest discover -s dicts/tester -p test_v261.py -v`
og for Claude/Grok-rettelsene:
`python3 -m unittest discover -s dicts/tester -p test_v262.py -v`
og for krokverkstedet:
`python3 -m unittest discover -s dicts/tester -p test_v27.py -v`
og for flowblokkene:
`python3 -m unittest discover -s dicts/tester -p test_v28.py -v`
og for rimporten:
`python3 -m unittest discover -s dicts/tester -p test_v29.py -v`
og for innholdssjekken:
`python3 -m unittest discover -s dicts/tester -p test_v210.py -v`
og for smaksadvarslene:
`python3 -m unittest discover -s dicts/tester -p test_v211.py -v`
Disse har henholdsvis sju, fjorten, tjueén, femten, fjorten, seksten, fjorten og tretten tester med små,
midlertidige datasett og må ikke tolkes som verifikasjon av norsk uttalekvalitet.

Full suite er kjørt med `python3 -m unittest discover -s dicts/tester -v`
mot den komplette Norsk ordbank-ordlista (600 400 former i
`dicts/norsk-ordbank-bm/former-utf8.txt`). Resultat for 2.11.0: 199 tester, 0 feilet,
0 errors, 0 hoppet over.

- test_rim_bm.py: 27 bestått
- test_v21.py: 16 bestått
- test_v22.py: 7 bestått
- test_v23.py: 13 bestått
- test_v24.py: 14 bestått
- test_v25.py: 8 bestått
- test_v26.py: 7 bestått
- test_v261.py: 14 bestått
- test_v262.py: 21 bestått
- test_v27.py: 15 bestått
- test_v28.py: 14 bestått
- test_v29.py: 16 bestått
- test_v210.py: 14 bestått
- test_v211.py: 13 bestått

Kjørt lokalt med Python 3.14.8 (2.9.0–2.11.0: Python 3.14 i skymiljøet). Python 3.10-syntaks og workflow-YAML er
kontrollert. CI er konfigurert for 3.10 og 3.14 i `.github/workflows/tests.yml`,
men GitHub-kjøring er ikke utført her. Ingen Suno-/lydtest er utført.

## Evaluering
Før en endring i `Låtskriver.md` regnes som en forbedring: lag tekster til de
faste briefene med gammel og ny versjon, kjør `poeng` og `sammenlign`, og la
brukeren ta blindtesten (se `eval/README.md`). Ingen API-nøkkel: brukeren har
valgt bort automatisk generering og LLM-dommer. Testene ligger i
`eval/test_evaluer.py` og kjøres i samme CI-jobb som rim-bm
(`.github/workflows/tests.yml`, Python 3.10 og 3.14).

## Neste arbeid
1. Behold full suite med komplett datasett som regresjonskontroll ved nye endringer.
2. Flowblokker finnes fra 2.8.0, og `--streng` bruker grensen én fra 2.9.0.
   Neste: vurder om standardgrensen uten `--streng` også skal ned, og vurder å kreve minst ett flowskifte i rapvers på seksten bars.
   Verktøyets stavelsestall er anslag; test innstrammingen mot ekte låter og
   lyttelogger før den gjøres streng.
3. Vurder separate profilfiler og oppdeling av den store prompten uten å miste
   brukerens personlige regler. Dette er ikke gjennomført i første runde.
4. Deretter: uttalevalg per låt, bedre låtrapport, variasjonsarkiv for bilder
   og fortellinger (ikke bare ordrette kroklinjer) og Suno-eksport. Ikke
   framstill disse som ferdige funksjoner. Krokverkstedet finnes fra 2.7.0.
5. Fyll lyttelogger for låtene som er «klar for Suno» før nye regler skrives;
   reglene bør bygge på det som faktisk ble hørt.
6. Valg av lisens for kode/prompt og eventuell flytting av personlige regler
   til private filer er eierbeslutninger. Ingen lisens er valgt, og de
   personlige reglene er ikke flyttet i reviewrettelsene.
