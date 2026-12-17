---
name: latduell
description: Eksperiment for hele norske låter. Bruk kun når brukeren ber om /latduell eller kreativ konkurranse med tre uavhengige låtskisser.
disable-model-invocation: true
---

# Låtduell

Brief fra brukeren: $ARGUMENTS

Svar på bokmål. Gjelder nye hele låter. Ved omskriving eller bare refreng følger
du Låtskriver.md direkte. Du trenger tre separate skriveagenter. Hvis du mangler
dem, si fra og tilby å bruke tre skisser fra brukeren. Ikke simuler uavhengighet.

## Finn tre historier

Les Låtskriver.md og forberedelsene i .claude/skills/skriv-lat/SKILL.md.
Lag fem korte konsepter innenfor briefen. Gi hvert konsept en situasjon,
et ønske, noe usagt, en synlig detalj, en mulig signaturlinje og en vending.
Velg tre som skiller seg i handling eller perspektiv. Behold samme sjanger,
stemme og rammer. Bruk en ny arbeidsmappe fra
`mkdir -p .latduell && mktemp -d .latduell/runde.XXXXXXXX`. R under betyr
stien du fikk. Hold skissene utenfor tekster/ og favorittarkivet.

## Skriv hver for seg

Start tre skriveagenter med frisk kontekst parallelt. Send hver agent kun
briefen, dens eget konsept og denne oppgaven. Ingen verktøy eller filer.

> Skriv fire verslinjer og et helt refreng på bokmål. La én konkret handling
> røpe noe fortelleren ikke sier. Prøv en krok som kan få ny mening etter
> vers to. Prioriter muntlig språk, pust og særpreg. Lever bare [Verse 1]
> på egen linje, fire tekstlinjer, [Chorus] på egen linje og refrenglinjene.
> Ingen tittel, forklaring, linjenumre eller kontrollmerker.

Lagre svarene uendret som R/1.txt, R/2.txt og R/3.txt. Ved formatfeil eller
duplikat ber du den aktuelle agenten prøve igjen. Kjør

    python3 eval/latduell.py R blind R/1.txt R/2.txt R/3.txt

## Velg blindt

Send kun briefen og den nummererte utskriften til en ny leseragent uten
verktøy eller historikk. Be om en kort vurdering av hver skisse ut fra
minneverdig linje, lyst til å høre neste vers, særpreg, undertekst og
sangbarhet. Be om én vinner og tre forskjellige linjer fra denne, inkludert
kroken, med linjenumre. Dette er et redaksjonelt valg i skriveprosessen.
Det teller aldri som en brukerstemme i eval/.

Hvis brukeren ber om å velge selv, vis skissene og vent på bokstav og tre
linjenumre i stedet. Gjenoppta med `python3 eval/latduell.py R vis`.
Registrer det faktiske valget, for eksempel

    python3 eval/latduell.py R velg B 2 4 5

## Fullfør vinneren

Bygg videre på vinnerskissen. De tre linjene er låst ordrett. Bruk
krokverkstedet til å teste den valgte kroken og finne reserver. Behold
kroken gjennom alle pass. La vers to endre hva vi hører i siste refreng
der det passer. Bruk endelig seksjonsrekkefølge og merker fra profilen.

- Rap og Hoggorm følger skriv-lat steg 1–6 med dette krokvalget.
- Sang og blandet følger Låtskriver.md. Kjør rim-bm med --sjekk --profil sang
  som informasjon. Ikke tving teksten gjennom streng port.

Kjør etter første utkast, etter hver retting og på den rene sangteksten
før levering (uten tittel, rapport, kodegjerder eller lyttelogg):

    python3 eval/latduell.py R sjekk R/ren.txt

Oppdater R/ren.txt fra gjeldende tekst hver gang. Ved feil gjenoppretter du
vinnerlinjene og endrer nabolinjene. Meld uløste rimproblemer åpent. Lever
etter profilens format og oppgi vinnerbokstav, de tre linjene og status på
kontrollen. Ikke lagre private skisser i git.
