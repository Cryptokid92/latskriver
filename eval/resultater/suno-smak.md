# Smakssignal fra Suno-biblioteket (2026-12-12)

Spørsmål: hvilke målbare trekk har låtene du jobbet mest videre med i Suno? Mål: antall klipp per
tekst i `tekster/suno/` (`clip_count_in_library`, fra 1 til 325, median 8). Det er investering, ikke
en dom, og nyere låter rimer mer fordi verktøyene kom til (rene rim mot dato: +0,66). Derfor er
oktober og november regnet hver for seg. Skript: `python3 eval/suno_smak.py`.

226 tekster med minst åtte verslinjer og et refreng.

| Trekk | alle | oktober | november |
|---|---|---|---|
| verslinjer | +0.06 | +0.01 | +0.06 |
| vers_stav | +0.03 | +0.06 | +0.02 |
| hook_stav | +0.02 | -0.02 | +0.05 |
| pronomenstart | -0.16 | -0.06 | -0.36 |
| tall_i_vers | +0.01 | +0.13 | -0.20 |
| adlib_andel | +0.18 | +0.33 | -0.06 |
| ekko_andel | +0.12 | +0.13 | +0.09 |
| rene_rim | +0.14 | +0.10 | +0.04 |
| rimandel_vers | +0.13 | +0.06 | +0.09 |
| bildeandel | -0.02 | -0.02 | -0.05 |
| portfeil | -0.11 | -0.09 | +0.01 |
| engelsk_ukjent | -0.04 | -0.05 | +0.07 |
| unike_linjer | +0.20 | +0.20 | +0.15 |
| hook_linjer | -0.09 | +0.02 | -0.25 |

Spearman-korrelasjon med antall klipp. Med cirka hundre tekster er |rho| under 0,2 svakt.

## Hva det betyr

Holder i begge månedene eller tydelig i én:

- **Mindre gjentakelse.** Låter med flere unike linjer fikk flere klipp (+0,20 / +0,15).
- **Start med handlingen.** Færre verslinjer som begynner med jeg/du/vi/de henger sammen med flere
  klipp i november (−0,36), som smaksregelen fra favorittene sier.
- **Ad-libs.** Flere linjer med ad-lib i oktober (+0,33), ingenting i november.

Ingen støtte når måneden holdes fast:

- **Rene rim** (+0,10 / +0,04) og **antall portfeil**. Rimporten er ikke det som skiller låtene du
  gikk videre med. Blindtesten viste likevel at løkka hjalp Hoggorm og rap, så porten beholdes der.
- **Bildeandel** (−0,02 / −0,05). Kravet om noe konkret i hver linje skiller ikke.
- **Tall i versene** (+0,13 / −0,20). Regelen «minst ett tall» har ikke støtte.
- **Linjelengde** i vers og krok.

Dette er korrelasjon i et lite og skjevt utvalg, ikke bevis. Bruk det til å velge hva som kuttes
først når prompten strammes inn, og test endringen med blindtesten.
