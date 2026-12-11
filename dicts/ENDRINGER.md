# Endringer fra 2.10.0 til 2.11.0

Smaksregler fra favorittene i `fornoyd/` (fire låter), uten å legge låtene eller sitater fra dem i repoet. Sammenligningsgrunnlag: 32 andre tekster i `tekster/` (strofe-klar, strofe-brukt uten favoritten, la-liga, sommer, diverse).

- Låtskriver.md: ny del «Smak fra favorittene» i Hoggorm-profilen (krok som holdning med tittelen først, motpart, kontrastlinje, start med handlingen, tall, ett sårbart øyeblikk, talemål også i rimposisjon, rim som ikke synes, ad-libs som svarer, kort intro og outro, bro med gjentakelse, lange verslinjer). Kroklinjeregelen gjelder nå tittellinja; de andre kroklinjene kan være lengre. Ekko-ad-lib er «høyst cirka en av tre», ikke «en av fem».
- `--sjekk` i Hoggorm-profilen gir tre advarsler (`smak_funn`), som ikke stopper porten:
  - `[pronomen]`: over 60 % av linjene i et vers på minst åtte linjer starter med jeg/du/vi/de/det. Favorittene: 26 % av verslinjene, høyst 46 % i ett vers. De andre: 53 %.
  - `[tall]`: ingen tall eller klokkeslett i versene. Alle fire favorittene har det; 14 av de 32 andre har det ikke.
  - `[ad-libs]`: over 60 % av ad-libsene gjentar siste ord. Favorittene: 30 % (høyst 45 %). La-liga: 94 %.
- Kalibrering: ingen favoritt får smaksfunn. Av de 32 andre får 24 minst ett (pronomen 21 vers, tall 14 låter, ekko 6 låter).
- Målt, ikke endret: ingen av favorittene består `--sjekk --streng`. Rene rim i rimposisjon: 15–67 %. Avvikene er assonans og skjeve rim i ellers sterke linjer, ulike vers- og hooklengder og beskrevne merker. Porten er derfor strengere enn favorittene på rim; det er et bevisst valg fra 2.9 og er ikke endret her.
- 13 nye tester i `test_v211.py`, til sammen 199.

# Endringer fra 2.9.0 til 2.10.0

Innholdssjekk ved siden av rimporten, etter de svake versa i «Øverste plassen»: rimporten fanget rimene, men ikke fyllinjene, gjentakelsene og de få bildene.

- `--sjekk` melder nå også innhold, i vers og `[Rap]` (hook, bro og outro gjentar med vilje):
  - `[fyll]`: en kort hale på slutten av linja som bare sier at noe er noe, med fyllord («…, det er ikke stresset», «den er på fall»). Stopper porten.
  - `[hale]`: samme hale uten fyllord («det var trygt»). Advarsel, fordi det kan være en bevisst kontrast.
  - `[rimord]`: rimordet er partnerordet med forledd (betalt/talt, utrygt/trygt), eller partnerordet står igjen inne i linja («Hu legger ett nytt ord på bordet / Og ingen ved bordet tar ordet»). Stopper porten. En ny konsonant foran (topp/stopp) er et ekte rim og gir ikke funn.
  - `[bilder]`: under halvparten av linjene i et vers på minst åtte linjer har noe konkret (et substantiv som ikke er abstrakt, eller et egennavn). Stopper porten. I kortere vers, og for enkeltlinjer, er det advarselen `[abstrakt]`.
  - `[gjentatt]`: samme ordstamme tre ganger i ett vers (lappen ×3). `[omskriving]`: tre like ord på rad i nabolinjer. `[likt bilde]`: nabolinjer som deler to innholdsord. `[fyllfrase]`: «du vet», «liksom», «på en måte» og lignende. Alle er advarsler.
- Portlinja viser bildeandelen: `· bilder 30/32 verslinjer`. JSON-porten har `bildelinjer` og `verslinjer`.
- Substantiv kjennes igjen ved bøyning i ordbanken (har formen `-ene`). Abstrakte ord står i `ABSTRAKT` og endelsene i `ABSTRAKT_SUFFIKS`; tid og sekkeord («natt», «ting», «følelse») teller ikke som bilder.
- Kalibrering: på «Øverste plassen» gir sjekken seks innholdsfeil (fire fyllhaler og to gratisrim) i tillegg til de sju rimfeilene. På 21 andre låter i `tekster/` (strofe-klar, strofe-brukt, la-liga, sommer 01–05) stopper innholdsdelen porten fire ganger: utrygt/trygt, betalt/talt, regningen/beregningen og «og det er helt rett».
- Det som ikke fanges: at et vers forteller samme handling flere ganger med ulike ord (vers én i «Øverste plassen»). Det krever å forstå meningen og vurderes fortsatt ved lesing.
- `test_v29.py`: én testlinje er skrevet om fordi den gjentok rimordet inne i linja. 14 nye tester i `test_v210.py`, til sammen 186.

# Endringer fra 2.8.0 til 2.9.0

- Rimport: `--sjekk --streng` gir `GODKJENT` eller `IKKE GODKJENT` med returkode 1, og andelen rimkrav som har rent rim-bm-treff. JSON har `port` (godkjent, rimkrav, rimkrav_oppfylt, rimandel, feil, advarsler).
- Rimskjemamerke `{rim AABB}` på egen linje, som flowmerkene. Skjemaet gjentas over linjene til neste rimmerke eller seksjon; `X` eller `-` er en fri linje. En bokstav som står alene i en full runde er en merkefeil.
- Uten rimmerke: i vers og `[Rap]` må linje to og fire i hver firergruppe rime rent på en annen linje i gruppa (dekker AABB, ABAB, ABCB og kjeder). Andre seksjoner har ingen rimkrav uten merke.
- Porten stopper på manglende rim, skjevt rim og assonans (godtatt med advarsel i sangprofilen), samme ord, trykklette småord i rimposisjon (`det`, `den`, `som` …), flowavvik over én (`FLOW_AVVIK_STRENG`), refrengavvik, «...» og klisjeer. Gjenbruk, gjentakelser, merker, uttale og ad-libs er advarsler.
- Hver rimfeil får opptil fem rene rim på partnerordet, vanlige ord først og nærmest i stavelsestall, uten ord som allerede er sluttord i låta.
- `--tekst` tar flere filer og laster indeksen én gang. JSON blir da en liste med `fil` per post; én fil gir samme form som før.
- Ny ferdighet `.claude/skills/skriv-lat/`: skriv, kjør porten og rett, høyst tre runder, og lever kort.
- 16 nye tester i `test_v29.py`, til sammen 172.

# Endringer fra 2.7.0 til 2.8.0

Portert fra PR #6 (skrevet mot 2.6) og tilpasset 2.6.2 og 2.7.0.

- Eksplisitte flowblokker: `{flow A}` eller `{flow A 10}` på egen linje starter en blokk med navn og valgfritt stavelsesmål (`{flyt A}` godtas). Blokka varer til neste flowmerke eller seksjonsmerke. Merkene telles ikke som tekst og er usynlige for gjenbruk-, klisjé-, uttale- og krokverkstedsjekken. Ukjente `{...}`-merker gir en advarsel.
- `--tekst` skriver `Flow:` per seksjon. JSON har `blokker` (flow, mål, linjenumre, stavelser) per seksjon og `flow` per linje.
- `--sjekk` sammenligner linjer med samme flownavn på tvers av seksjoner, mot målet eller det vanligste tallet. Melder avvik over tre, ulike mål for samme flow og verslinjer uten flowmerke. Et planlagt flowskifte på ulike steder i versene gir ikke lenger falske vers-funn.
- Uten flowmerker er sjekken uendret (vers én mot vers to, linje for linje, ±3).
- Låtskriver.md: flowplan i pass én, egen del om flowblokker med kontrollkopi, sammenligning per blokk i pass tre og rapreglene, og stavelseslinja i leveransen gruppert per blokk. Eksemplene bruker rene seksjonsmerker.
- 14 nye tester i `test_v28.py`, til sammen 156. PR-ens versjonstest er utelatt, siden den bare speilet versjonsnummeret.

# Endringer fra 2.6.2 til 2.7.0

- `--krok "linje" "linje"`: krokverksted. Viser stavelser (fem–ni), sluttrim, antall rene og vanlige rim, multi, klisjeer og tidligere bruk per kandidat. `--json` gir én post per kandidat.
- «Brukt før» bruker samme arkivregel som `--sjekk`: implisitt Hoggorm-arkiv bare i Hoggorm-profilen, `--fasit` i alle profiler. `--profil` og `--fasit` er nå tillatt med `--krok` i tillegg til `--sjekk`.
- Klisjésjekken er skilt ut som felles hjelpefunksjon; `--sjekk` gir samme funn som før.
- Seksjonsmerker: første versjon har rene merker, og beskrivelser legges til etter lytting. Rene versmerker (`[Verse 1]`) gir ikke lenger rapvarsel i rap- og Hoggorm-profilen; kravet om `rap` gjelder versmerker med beskrivelse. Varsler om instrumenter, stemme og produksjon i merkene er formulert som påminnelser, ikke forbud.
- Låtskriver.md har et krokverksted mellom pass én og pass to, krokvalg i leveransen, en lyttelogg-regel, den nye merkeregelen og en strengere variasjonsregel i Hoggorm-profilen. Malen ligger i `maler/lyttelogg.md`.
- 15 nye regresjonstester, til sammen 142. `test_v26.test_profiles` bruker nå et beskrevet versmerke, fordi et rent merke ikke lenger skal gi rapvarsel.

# Endringer fra 2.6.1 til 2.6.2

- Cache-nøkkelen inkluderer skriptets innholdshash og absolutte datastier. Fullsuite-testene bruker egen midlertidig cache.
- Apostrofer i sammentrekninger er ikke trykkmerker. Vanlige og typografiske apostrofer holdes inne i ord ved teksttelling; trykknotasjonen i uttalefilene virker fortsatt.
- Pre-Hook, Post-Chorus og tilsvarende norske navn er egne seksjonstyper; tankestreker støttes. Seksjonstype avgjøres av navnet, ikke stemmebeskrivelsen.
- Ekkosjekken virker via pre-refreng og oppdager hele kroklinjer sitert i pre-refreng. Tomme første vers slår ikke av stavelsessammenligningen; tomt første refreng skjuler ikke ekko mot det følgende refrenget.
- Versmerker må ha `rap` som eget ord. HÅN er et eksplisitt unntak fra bokstaveringsvarsel bare i Hoggorm-profilen; andre egne ord fritas ikke automatisk.
- Identiske Markdown-referanser gjenkjennes per kodeblokk, selv med en separat stilprompt. Andre tekstblokker i samme fil sammenlignes fortsatt.
- Uleselig tekstfil gir kort feilmelding og returkode 2, før indeksen lastes. Kontrollflagg valideres også før innlasting. Manglende ordliste peker på `lag-ordliste.py`; personlig reservesti er fjernet.
- `gjennom` har lydformen `jennom`, med uendret rimnøkkel. `way wæi` er lagt til som eksplisitt engelsk uttale for promptens `meg / way`.
- Promptens misvisende norsk/engelsk-eksempler er presisert. Lydrim er eksplisitt en underkategori av rent rim. Versjonshistorikk er flyttet ut av arbeidsinstruksjonen. De felles stemmereglene er beholdt som besluttet.
- Dokumentasjonen presiserer at `RIM_BM_FASIT` bare brukes implisitt i Hoggorm; miljøtabellen er rettet, historiske filer merket, og CI for Python 3.10/3.14 lagt til.
- 21 nye regresjonstester, til sammen 127.

## Historisk CLI-kompatibilitet

Den gamle v1-varianten hadde ikke nødvendigvis `--versjon` og brukte en bokstavbasert metode. `--skrift` gjenskaper ikke alle v1-detaljer. `--min-key` godtas fortsatt som et ubrukt kompatibilitetsargument. Batch og flere vanlige søkeord støttes fra 2.1; eldre varianter kunne ignorere ord etter det første.

# Endringer fra 2.6 til 2.6.1

- Gjenbrukskontrollen hopper bare over identisk normalisert hovedtekst i samme linjerekkefølge. Delvis overlapp og gjentatte referansekroker skjuler ikke lenger gjenbruk.
- Tomme, navngitte seksjoner beholdes i tekstrapporten. `--sjekk` varsler om refreng uten hovedtekst og sammenligner også null linjer med øvrige refreng.
- Rimloggen i `--tekst` bruker samme første uttalevariant som linjeanalysen. `--par` undersøker fortsatt alle varianter. JSON-rimpar angir `uttalevalg`.
- JSON for enkelt- og batchsøk beholder eksisterende felt og får `sokemodus`. Assonanssøk får også `assonans_score` per returnert ord. Den beste kvalifiserte uttalevarianten bestemmer score og rangering. Tekstutskriften viser score i prosent.
- Låtskriverprompten presiserer at stavelser bare jevnes ut mellom linjer som deler flow eller melodi. Planlagte flowskifter beholdes; automatisk flowblokkkontroll er ikke innført.
- 14 nye regresjonstester, til sammen 106.

# Endringer fra 2.5 til 2.6

- Kontrollprofilene `sang`, `rap` og `hoggorm`; Hoggorm er standard. Bare Hoggorm bruker det implisitte favorittarkivet og ad-lib-sammenligningen.
- Pre-refreng er en egen seksjon. Refrengkontrollen sammenligner også antall linjer.
- Promptregler for avgrenset omskriving og ordrett bevaring av låste linjer.
- 7 nye regresjonstester, til sammen 92.

# Endringer fra 2.4 til 2.5

- Stum d i vanlige bøyde rd-ord: `ordet` rimer på `sporet`, `gjorde` på `spore`, `harde` på `klare`, `gjerde` på `flere`. Lydformene ligger i `uttale-standard.txt`. `verden`, `order`, `herde`, `byrde` og `garde` beholder uttalt d, så `verden` / `ferden` ikke lenger er treff.
- `--par` merker `· multi` når et rent treff har to eller flere vokalkjerner i nøkkelen (`gata / data`). Enstavelsesrim som `kald / skall` merkes ikke.
- `--tekst` merker multi, flerordsrim (de to siste ordene rimer parvis) og innrim mot sluttordet. Rimskjemaet er uendret.
- `--sjekk` melder `...` i teksten, og falsett, belting, Anthemic og produksjonsord i `[]`. Tre klisjeer lagt til fra Låtskriver.md.
- Dokumentert assonans-eksempel for mynter/begynner er 92 %, som verktøyet skriver ut.
- 8 nye tester, til sammen 85.

# Endringer fra 2.3 til 2.4

- `--tekst lat.txt --sjekk`: låtsjekk. Melder gjenbruk (fire ord eller mer på rad som står i en tidligere låt), gjentatte ord i versene, versmerker uten «rap», instrumenter i merkene, ad-libs i versene mot favorittene, hook som avviker fra første gang, stavelser i vers to mot vers én (mer enn tre i avvik), vers som slutter på samme ord som starten av hooken, klisjeer fra Låtskriver.md, og uttalevarsler for Suno (enkeltbokstaver, ord i store bokstaver, ord som ikke finnes i ordbanken eller egne-ord).
- Tidligere låter hentes fra `artists/Hoggorm/studio/fornoyd` og `tekster` (kodeblokker i .md, hele .txt). Andre mapper: `--fasit DIR` (kan gjentas) eller `RIM_BM_FASIT` (kolon-separert). En fasitfil der over halvparten av linjene er like, regnes som samme låt og hoppes over.
- Lydregler: skj → sj, og hj-, hv-, gj- i starten av ord → j, v, j (skjønner → sjønner, hjem → jem). Rimnøkler er uendret.
- Assonans: konsonanttype teller 40 % (var 30 %), så lik vokal med helt ulike konsonanter (cash/nær) blir «svak».
- 14 nye tester, til sammen 77.

# Endringer fra 2.2 til 2.3

- Assonans (vokalklang) for rap. `--par` viser «assonans 94 % (sterk)» når rimet ikke treffer, for eksempel mynter/begynner. Scoren sammenligner vokalene fra trykket og ut (trykkvokalen teller dobbelt, nære vokalpar som e/æ og o/å teller halvt) og konsonanttype (40 %). Grader: sterk ≥ 85 %, middels ≥ 65 %, svak ≥ 50 %.
- `rim-bm ord --assonans`: søk etter vokalklang, sortert etter score. Kan ikke kombineres med `--skjevt`.
- `--tekst` merker assonans mot de to forrige linjene og lister dem under «Assonans». Rimskjemaet endres ikke; bokstavene gjelder fortsatt bare rene og skjeve rim.
- Egen ordliste `egne-ord.txt` (eller `--egne FIL` / `RIM_BM_EGNE`): slang, engelske ord og stedsnavn. Valgfri lydform per ord. Egne ord rangeres først og teller som vanlige. `uttale.txt` går foran egne-ord.txt. Cachen bygges på nytt når fila endres.
- 12 nye tester, til sammen 62.

# Endringer fra 2.1 til 2.2

- Tegn i ord du skriver inn fjernes igjen: `--par kald. skall` gir treff, som i 2.0. Punktum som stavelsesskille gjelder nå bare lydformer i uttalefila.
- Cachen ryddes: de tre sist brukte indeksene per modus beholdes, eldre slettes. En indeks som brukes, merkes som nylig brukt. Gamle midlertidige filer slettes etter en time. I 2.1 ga hver endring i uttale.txt en ny indeks på cirka 15 MB som aldri ble slettet.
- Generell trykkregel for -het: h-en regnes til suffikset. Virkelighet, ærlighet, hemmelighet, evighet, sikkerhet, ensomhet og enighet får trykk på første stavelse uten unntak i uttalefila.
- Generell trykkregel for hiatus: i eller e rett foran trykklett e eller o, og o etter i eller e, er trykklette i ord som ender på -ie, -io eller -eo, også bøyd (familien, familiene, radioen). Studio, video, familie, historie, studie og komedie får riktig nøkkel. Ord med trykk på -i (parti, partiet, energien, geografien) er uendret.
- 7 nye tester, til sammen 50.

# Endringer fra 2.0 til 2.1

- Flere eksplisitte uttalevarianter med `|`; alle indekseres og vurderes ved søk og parsjekk.
- Punktum kan skille vokalkjerner i uttalefila. Protein og koffein har tre stavelser uten å ødelegge ekte diftonger i stein og vei.
- Eksplisitte trykkrettelser for radio, mulighet, kjærlighet, planet og komet; to lesninger av finere.
- Fred/sted finner hverandre. Min/fin kan treffe under den registrerte lange uttalen; den korte varianten beholdes.
- `--batch` og flere vanlige søkeord gir separate resultater med én datainnlasting.
- JSON viser metode, variantliste og at resultatet er et anslag. Tekstrapporten varsler når den bruker første av flere uttaler.
- Positive argumentverdier valideres, og moduser som ikke kan brukes sammen avvises.
- Unicode normaliseres til NFC. Ordlista dedupliseres ved indeksering.
- Standarduttaler skilles fra egne uttaler. Oppgradering fra 2.0 tar sikkerhetskopi og bevarer egne endringer.
- Unike temporære cachefiler; ingen automatisk sletting av andres datasettcacher.
- 16 nye tester, i tillegg til de 27 eksisterende. De konkrete ordeksemplene er unntaksdata, ikke en påstand om generell fonetisk fullstendighet.
