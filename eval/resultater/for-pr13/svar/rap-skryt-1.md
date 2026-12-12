Rim: rim-bm

Arbeidslogg: rim-bm 2.8.0 (`--versjon` og `sol` virker). `tekststudie.md`, `spilleliste.md` og `studier/` finnes ikke i arbeidsmappa, og jeg fant ingen utfylte lyttelogger i `tekster/`. Briefen nevner ikke noe sted, så bygda er navnløs. Det er ikke en Hoggorm-tekst, så de generelle reglene gjelder.

## Pass én: konsept

1. **Premiss:** Jeg-forteller. Han er bygdas selverklærte kjendis, med bilde over frityren, en karaokepokal av plast og ordføreren på dansegulvet. I vers to tar han nattbussen til byen. Der kjenner ingen ham, og han ler av seg selv på trappa. Så kommer han hjem og er konge igjen. Kroken skifter mening underveis. Etter vers én er det skryt, og etter vers to er det selvironi.
2. **Sjanger:** fest-rap, mannlig vokal, 92 BPM. Versene er rappet, og hooken er kort og ropt i kor.
3. **Form R:** Hook (4) → Verse 1 (16 bars) → Hook (4) → Verse 2 (16 bars) → Hook (4) → Outro (2). Det gir omtrent førtiseks takter med tekst. Med intro og mellomspill blir det rundt to til to og et halvt minutt, avhengig av arrangementet.
4. **Tittel og krok:** «Konge til bussen går»
5. **Adresse:** jeg-rapport. Vakta og bartenderen sier hver sin replikk i direkte tale (vers to).
6. **Kontrast:** hjemme og byen. Han er kjent på kiosken og ingen i baren.
7. **Flowplan:** `Hook: H=6 · Verse 1: A=10 (bar 1–8), B=12 (bar 9–16) · Verse 2: A=10 (bar 1–8), B=12 (bar 9–16)`. Flowskiftet ved bar ni er raskere og mer listepreget.
8. **Rimskjema:** Hook AAAA. Begge versene er AABB, med multi eller innrim i hver firebarsgruppe.
9. **Rimord til «går»:** rim-bm går gir blant annet får, står, når, slår og hår. Jeg bruker får, og rår (bekreftet med `--par`).

## Krokvalg

Jeg testet tretten kandidater fra ulike vinkler med `rim-bm --krok` (påstand, ordre, spørsmål, klokkeslett, bilde, vri på kjent uttrykk og direkte tale). Ingen av dem var brukt før eller sto på klisjélista.

- **Valgt: «Konge til bussen går»** (6 stavelser, «år», 66 vanlige rene rim). Linja er skryt og selvironi på én gang, og den har et konkret bilde og en tidsfrist. Etter vers to betyr den noe nytt.
- Reserve: «Verdenskjent i bygda» (6, multi). Den er morsom, men sluttordet har null vanlige rene rim og kan ikke bære rimparet i hooken.
- Reserve: «Alle her vet hva jeg heter» (8). Det er bare en påstand, uten handling eller vri, og den er svakere enn bussen som bilde.

## Pass to: hook

```text
[Hook]
Her er det meg som rår      6
Konge til bussen går        6
Ta bildet mens du får       6
Konge til bussen går        6
```

## Pass tre: ferdig tekst

```text
[Hook]
Her er det meg som rår
Konge til bussen går
Ta bildet mens du får
Konge til bussen går

[Verse 1]
Bildet mitt henger over frityren
Månedens kunde – se på frisyren
Pølse i lompe, hun vet hva jeg tar
Sennep og sprøløk, og den er alt klar
Så over veien og inn i salen
Der står pokalen min fra finalen
Karaoke, gull – den er bare plast
Ingen får mikken, for den sitter fast
Dansa med ordføreren i fjor på festen
Han trygla om en dans til, men jeg tok presten
Sjåføren venter når han ser at jeg løper
Jeg er den eneste på bussen som kjøper
Hele salen roper når jeg står på bordet
Halvparten er kusiner, ta meg på ordet
Bordet knekker, vaktmesteren sukker og ler
Han henter limet, for det er hver gang det skjer

[Hook]
Her er det meg som rår
Konge til bussen går
Ta bildet mens du får
Konge til bussen går

[Verse 2]
I byen har ingen hørt det navnet
Vakta ser kortet: «Hvor har du havnet?»
«Det vanlige», sier jeg ved baren
Bartenderen glor: «Hva er det, karen?»
Ned i kjelleren, jeg griper mikken
Ett vers, og så kutter de musikken
Ingen her inne har engang klappa
Jeg ler av meg selv nede på trappa
Nattbussen tilbake, jeg sovner mot ruta
Jeg våkner når sjåføren trykker på tuta
Lyset står på i luka idet vi stopper
Tre søskenbarn står der i sluddet og hopper
De roper navnet som om jeg kom hjem med gull
Jeg var borte i tre timer og kom hjem full
I byen var jeg bare han nye tosken
De får beholde baren, jeg har kiosken

[Hook]
Her er det meg som rår
Konge til bussen går
Ta bildet mens du får
Konge til bussen går

[Outro]
Konge til bussen går
Den går bare to ganger om dagen
```

## Stavelser

- Hook — H=6: 6 6 6 6 (likt alle tre gangene)
- Verse 1 — A=10: 10 10 10 10 | 10 10 10 10 · B=12: 12 12 12 12 | 12 12 12 12
- Verse 2 — A=10: 10 10 10 10 | 10 10 10 10 · B=12: 12 12 12 12 | 12 12 12 12
- Outro — 6 · 10. Den siste linja er en snakket slagreplikk.
- Ingen ad-libs.

Jeg kjørte en kontrollkopi med flowmerker gjennom `rim-bm --tekst --sjekk --profil rap`. Den bekreftet tellingene. Sjekken ga bare uttalevarselet nedenfor. Varslene om gjentatt «bussen» og «hjem» er rettet.

## Rimlogg

- Hook: rår / går / får — rim-bm, rene. Den gjentatte kroklinja teller ikke som nytt par.
- V1 bar 1–8: frityren / frisyren (multi) · tar / klar · salen / finalen (multi, innrim: pokalen) · plast / fast — rim-bm
- V1 bar 9–16: festen / presten (multi) · løper / kjøper (multi) · bordet / ordet (multi) · ler / skjer — rim-bm
- V2 bar 1–8: navnet / havnet (multi) · baren / karen (multi) · mikken / musikken (multi) · klappa / trappa (multi) — rim-bm
- V2 bar 9–16: ruta / tuta (multi) · stopper / hopper (multi) · gull / full · tosken / kiosken (multi) — rim-bm
- Forkastet: mai / nei. Det ga ikke treff i rim-bm («ai» mot «æi»), så linja er skrevet om til festen / presten.

## Uttale

- **rår:** sjeldent ord. Det skal ha lang å og ikke bli «rar».
- **Bildet:** stum d («bil-le»). Gjelder både hooken og første verslinje.
- **mikken:** slang for mikrofonen og ikke i ordbanken. Det kan bli uttalt med engelsk preg.
- **karaoke:** trykket ligger på «o».
- **sprøløk:** sammensetning som kan bli slurvet i rask flyt.

## Svakest

Replikken «Hvor har du havnet?» er den mest anstrengte linja. En vakt ville heller ha sagt noe som «Har du gått deg vill?», og her er det rimet som styrer. Mulig kutt: outroen kan stoppe på «Konge til bussen går» hvis beatet slutter stramt, men da forsvinner den siste vitsen.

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
