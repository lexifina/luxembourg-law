<!-- lawwatch: written from data/checks by the check trail; edit the records, not this page -->

# Surveillance : ce qui est lu et ce qui en résulte

[English](README.en.md)

Comment global-law surveille chaque pays : [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). Cette page fait de même pour Luxembourg seulement : chaque lecture d’une source officielle, sa date et ce qui en est ressorti (actes ajoutés, modifiés et retirés). La forme lisible par machine est dans [data/checks/](../data/checks/) (JSON Lines, schéma `lexifina-check/1`), dans `git log` sous forme de commits `Kind: check`, et mois par mois dans [checks/](checks/).

**Dernière vérification :** 2026-12-22 15:09 UTC, Données ouvertes de Legilux (Journal officiel et textes consolidés) : 335 adresses lues ; 0 ajoutés, 0 modifiés, 0 retirés ; la vérification a échoué ; 83 non publiés, dont 35 sans motif. Signalements: `unexplained-gap`, `publish-lag`.

## Sources

| Source | Dossiers | Fréquence | Dernière vérification réussie | Dernier résultat | État |
| --- | --- | --- | --- | --- | --- |
| [Données ouvertes de Legilux (Journal officiel et textes consolidés)](https://data.legilux.public.lu/) | `constitution/`, `loi/`, `memorial-b/loi/`, `data/actes/loi.csv` | chaque jour | 2026-12-15 05:20 UTC | la vérification a échoué | surveillée: le canal de données ouvertes (CC BY 4.0) dont le dépôt est tiré ; le site web n’est pas parcouru |
| [Juridictions judiciaires sur data.public.lu (Administration judiciaire) : Cour de cassation](https://data.public.lu/fr/datasets/cour-de-cassation-1/) | `jurisprudence/` | — | — | — | en pause: la jurisprudence attendra que la législation soit entièrement surveillée |
| [Avis du Conseil d’État sur data.public.lu](https://data.public.lu/fr/datasets/avis-du-conseil-detat/) | `avis/` | — | — | — | en pause: avis sur des projets, pas du droit : ils attendront, comme la jurisprudence, que la législation soit entièrement surveillée |
| [Chambre des Députés sur data.public.lu : projets et propositions de loi](https://data.public.lu/fr/organizations/627e56d3a9bc6b2dd946a3ea/) | `data/chambre/` | — | — | — | en pause: projets de loi, pas du droit : ils attendront, comme la jurisprudence, que la législation soit entièrement surveillée |

## Les 30 derniers jours

| Début (UTC) | Source | Lues | Ajoutés | Modifiés | Retirés | Non publiés (sans motif) | Résultat | Commits |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2026-12-22 15:02](checks/2026-12.md#lu-legilux-20261222t150234z) | legilux | 335 | 0 | 0 | 0 | 83 (35) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-22 14:02](checks/2026-12.md#lu-legilux-20261222t140238z) | legilux | 335 | 0 | 0 | 0 | 83 (35) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-22 13:02](checks/2026-12.md#lu-legilux-20261222t130234z) | legilux | 335 | 0 | 0 | 0 | 83 (35) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-22 12:02](checks/2026-12.md#lu-legilux-20261222t120234z) | legilux | 335 | 0 | 0 | 0 | 83 (35) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-22 11:02](checks/2026-12.md#lu-legilux-20261222t110234z) | legilux | 335 | 0 | 0 | 0 | 83 (35) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-22 10:02](checks/2026-12.md#lu-legilux-20261222t100234z) | legilux | 335 | 0 | 2 | 0 | 83 (35) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-22 09:02](checks/2026-12.md#lu-legilux-20261222t090234z) | legilux | 341 | 0 | 2 | 0 | 83 (35) | la vérification a échoué `unexplained-gap` `publish-lag` | [3](https://github.com/lexifina/luxembourg-law/compare/0cf8d9b83253...67f431671e14) |
| [2026-12-22 08:02](checks/2026-12.md#lu-legilux-20261222t080234z) | legilux | 335 | 0 | 9 | 0 | 83 (35) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-22 05:02](checks/2026-12.md#lu-legilux-20261222t050238z) | legilux | 338 | 6 | 0 | 0 | 83 (26) | la vérification a échoué `unexplained-gap` `publish-lag` | [2](https://github.com/lexifina/luxembourg-law/compare/1117c5f8cc63...0cf8d9b83253) |
| [2026-12-21 15:02](checks/2026-12.md#lu-legilux-20261221t150233z) | legilux | 335 | 2 | 1 | 0 | 77 (24) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-21 14:02](checks/2026-12.md#lu-legilux-20261221t140238z) | legilux | 335 | 0 | 0 | 0 | 75 (23) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-21 13:02](checks/2026-12.md#lu-legilux-20261221t130232z) | legilux | 335 | 0 | 1 | 0 | 75 (23) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-21 12:02](checks/2026-12.md#lu-legilux-20261221t120232z) | legilux | 335 | 2 | 0 | 0 | 75 (23) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-21 11:02](checks/2026-12.md#lu-legilux-20261221t110233z) | legilux | 335 | 0 | 0 | 0 | 73 (23) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-21 10:02](checks/2026-12.md#lu-legilux-20261221t100232z) | legilux | 335 | 1 | 1 | 0 | 73 (23) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-21 09:02](checks/2026-12.md#lu-legilux-20261221t090237z) | legilux | 335 | 0 | 0 | 0 | 72 (23) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-21 08:02](checks/2026-12.md#lu-legilux-20261221t080235z) | legilux | 335 | 2 | 2 | 1 | 72 (23) | la vérification a échoué `unexplained-gap` `publish-lag` | [2](https://github.com/lexifina/luxembourg-law/compare/01e22a5e80b5...61e98c471761) |
| [2026-12-21 05:02](checks/2026-12.md#lu-legilux-20261221t050237z) | legilux | 335 | 0 | 0 | 0 | 70 (21) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-20 16:46](checks/2026-12.md#lu-legilux-20261220t164642z) | legilux | 335 | 0 | 0 | 0 | 70 (21) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-20 12:12](checks/2026-12.md#lu-legilux-20261220t121222z) | legilux | 335 | 0 | 0 | 0 | 70 (21) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-20 09:02](checks/2026-12.md#lu-legilux-20261220t090235z) | legilux | 335 | 0 | 3 | 1 | 70 (21) | la vérification a échoué `unexplained-gap` `publish-lag` | [2](https://github.com/lexifina/luxembourg-law/compare/767affb49216...7230ccc28b90) |
| [2026-12-20 05:02](checks/2026-12.md#lu-legilux-20261220t050238z) | legilux | 338 | 0 | 0 | 0 | 70 (18) | la vérification a échoué `unexplained-gap` `publish-lag` | [2](https://github.com/lexifina/luxembourg-law/compare/1c5854c8d747...767affb49216) |
| [2026-12-19 15:02](checks/2026-12.md#lu-legilux-20261219t150239z) | legilux | 336 | 0 | 0 | 0 | 70 (18) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-19 12:02](checks/2026-12.md#lu-legilux-20261219t120240z) | legilux | 337 | 0 | 0 | 0 | 70 (18) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-19 11:02](checks/2026-12.md#lu-legilux-20261219t110234z) | legilux | 336 | 0 | 0 | 0 | 70 (18) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-19 10:02](checks/2026-12.md#lu-legilux-20261219t100234z) | legilux | 337 | 0 | 0 | 0 | 70 (18) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-19 09:02](checks/2026-12.md#lu-legilux-20261219t090234z) | legilux | 335 | 0 | 0 | 0 | 70 (18) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-19 08:02](checks/2026-12.md#lu-legilux-20261219t080235z) | legilux | 335 | 0 | 3 | 0 | 70 (18) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-19 05:02](checks/2026-12.md#lu-legilux-20261219t050241z) | legilux | 338 | 5 | 2 | 0 | 70 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | [2](https://github.com/lexifina/luxembourg-law/compare/1ce0722541a5...ec3a49eef3b9) |
| [2026-12-18 12:02](checks/2026-12.md#lu-legilux-20261218t120235z) | legilux | 335 | 0 | 0 | 0 | 65 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-18 11:02](checks/2026-12.md#lu-legilux-20261218t110243z) | legilux | 335 | 3 | 0 | 0 | 65 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-18 09:02](checks/2026-12.md#lu-legilux-20261218t090234z) | legilux | 335 | 1 | 0 | 0 | 62 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-18 08:02](checks/2026-12.md#lu-legilux-20261218t080235z) | legilux | 335 | 0 | 0 | 0 | 61 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-18 05:02](checks/2026-12.md#lu-legilux-20261218t050239z) | legilux | 335 | 1 | 4 | 0 | 61 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-17 15:02](checks/2026-12.md#lu-legilux-20261217t150236z) | legilux | 335 | 0 | 0 | 0 | 60 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-17 14:02](checks/2026-12.md#lu-legilux-20261217t140244z) | legilux | 335 | 1 | 0 | 0 | 60 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-17 13:02](checks/2026-12.md#lu-legilux-20261217t130241z) | legilux | 335 | 0 | 0 | 0 | 59 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-17 12:02](checks/2026-12.md#lu-legilux-20261217t120236z) | legilux | 335 | 0 | 0 | 0 | 59 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-17 11:02](checks/2026-12.md#lu-legilux-20261217t110240z) | legilux | 335 | 0 | 0 | 0 | 59 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-17 10:02](checks/2026-12.md#lu-legilux-20261217t100238z) | legilux | 335 | 0 | 1 | 0 | 59 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-17 09:16](checks/2026-12.md#lu-legilux-20261217t091636z) | legilux | 335 | 0 | 0 | 0 | 59 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-17 05:02](checks/2026-12.md#lu-legilux-20261217t050241z) | legilux | 335 | 2 | 1 | 0 | 59 (15) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-16 15:02](checks/2026-12.md#lu-legilux-20261216t150235z) | legilux | 335 | 2 | 0 | 0 | 57 (14) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-16 14:02](checks/2026-12.md#lu-legilux-20261216t140237z) | legilux | 336 | 0 | 0 | 0 | 55 (14) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-16 13:02](checks/2026-12.md#lu-legilux-20261216t130236z) | legilux | 335 | 0 | 0 | 0 | 55 (14) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-16 12:02](checks/2026-12.md#lu-legilux-20261216t120235z) | legilux | 336 | 0 | 0 | 0 | 55 (14) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-16 11:02](checks/2026-12.md#lu-legilux-20261216t110235z) | legilux | 336 | 0 | 0 | 0 | 55 (14) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-16 10:02](checks/2026-12.md#lu-legilux-20261216t100235z) | legilux | 335 | 0 | 0 | 0 | 55 (14) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-16 09:02](checks/2026-12.md#lu-legilux-20261216t090237z) | legilux | 335 | 1 | 0 | 0 | 55 (14) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-16 08:02](checks/2026-12.md#lu-legilux-20261216t080235z) | legilux | 335 | 0 | 0 | 0 | 54 (14) | la vérification a échoué `unexplained-gap` `publish-lag` | — |
| [2026-12-16 05:02](checks/2026-12.md#lu-legilux-20261216t050239z) | legilux | 337 | 5 | 0 | 0 | 54 (14) | la vérification a échoué `unexplained-gap` `publish-lag` | [2](https://github.com/lexifina/luxembourg-law/compare/99e0f29af614...ace8bdfb5538) |
| [2026-12-15 05:02](checks/2026-12.md#lu-legilux-20261215t050239z) | legilux | 1015 | 0 | 0 | 0 | 50 (14) | changements constatés, signalés `unexplained-gap` `publish-lag` | — |
| [2026-12-14 05:02](checks/2026-12.md#lu-legilux-20261214t050239z) | legilux | 1018 | 0 | 0 | 0 | 50 (14) | changements constatés, signalés `unexplained-gap` `publish-lag` | — |
| [2026-12-13 05:02](checks/2026-12.md#lu-legilux-20261213t050242z) | legilux | 1022 | 0 | 0 | 0 | 50 (14) | changements constatés, signalés `unexplained-gap` `publish-lag` `verify-differ` | — |
| [2026-12-12 05:02](checks/2026-12.md#lu-legilux-20261212t050241z) | legilux | 1022 | 0 | 2 | 0 | 50 (14) | changements constatés, signalés `unexplained-gap` `publish-lag` | — |
| [2026-12-11 05:02](checks/2026-12.md#lu-legilux-20261211t050242z) | legilux | 1028 | 1 | 1 | 0 | 50 (12) | changements constatés, signalés `unexplained-gap` `publish-lag` `audit-disagrees` | [3](https://github.com/lexifina/luxembourg-law/compare/314bfdbaf045...cb930210b99f) |
| [2026-12-10 05:02](checks/2026-12.md#lu-legilux-20261210t050243z) | legilux | 1017 | 1 | 0 | 0 | 49 (12) | changements constatés, signalés `unexplained-gap` `publish-lag` | — |
| [2026-12-09 14:58](checks/2026-12.md#lu-legilux-20261209t145843z) | legilux | 1016 | 0 | 1 | 0 | 48 (12) | changements constatés, signalés `unexplained-gap` `publish-lag` | — |
| [2026-12-08 05:02](checks/2026-12.md#lu-legilux-20261208t050243z) | legilux | 1015 | 2 | 2 | 0 | 48 (12) | changements constatés, signalés `unexplained-gap` `publish-lag` | — |
| [2026-12-07 05:02](checks/2026-12.md#lu-legilux-20261207t050245z) | legilux | 1015 | 0 | 0 | 0 | 46 (10) | changements constatés, signalés `unexplained-gap` `publish-lag` `verify-differ` `audit-disagrees` | — |
| [2026-12-06 05:04](checks/2026-12.md#lu-legilux-20261206t050457z) | legilux | 1025 | 0 | 1 | 0 | 46 (10) | changements constatés, signalés `unexplained-gap` `publish-lag` `audit-disagrees` | [2](https://github.com/lexifina/luxembourg-law/compare/e0f64432e18b...f4644504c754) |
| [2026-12-05 05:02](checks/2026-12.md#lu-legilux-20261205t050244z) | legilux | 1026 | 0 | 0 | 0 | 46 (9) | changements constatés, signalés `unexplained-gap` `publish-lag` `verify-differ` | [2](https://github.com/lexifina/luxembourg-law/compare/5315ace96676...99763b6f55a0) |
| [2026-12-04 05:02](checks/2026-12.md#lu-legilux-20261204t050240z) | legilux | 1014 | 2 | 1 | 0 | 46 (9) | changements constatés, signalés `unexplained-gap` `publish-lag` | — |
| [2026-12-03 05:02](checks/2026-12.md#lu-legilux-20261203t050241z) | legilux | 1014 | 0 | 0 | 0 | 44 (9) | changements constatés, signalés `unexplained-gap` `publish-lag` | — |
| [2026-12-02 05:02](checks/2026-12.md#lu-legilux-20261202t050239z) | legilux | 1029 | 1 | 4 | 0 | 44 (9) | changements constatés, signalés `unexplained-gap` `publish-lag` `audit-disagrees` | [8](https://github.com/lexifina/luxembourg-law/compare/184562cf6865...c20eace15b2e) |
| [2026-12-01 05:02](checks/2026-12.md#lu-legilux-20261201t050240z) | legilux | 1019 | 0 | 2 | 0 | 43 (8) | changements constatés, signalés `unexplained-gap` `publish-lag` `verify-differ` | [3](https://github.com/lexifina/luxembourg-law/compare/d3d549516c77...0911a5a9ab87) |
| [2026-11-30 05:02](checks/2026-11.md#lu-legilux-20261130t050238z) | legilux | 1018 | 0 | 1 | 0 | 42 (8) | changements constatés, signalés `unexplained-gap` `publish-lag` `verify-differ` | — |
| [2026-11-29 05:02](checks/2026-11.md#lu-legilux-20261129t050237z) | legilux | 1015 | 0 | 2 | 0 | 42 (7) | changements constatés, signalés `unexplained-gap` `publish-lag` | — |
| [2026-11-28 05:02](checks/2026-11.md#lu-legilux-20261128t050236z) | legilux | 1035 | 1 | 13 | 0 | 44 (5) | changements constatés, signalés `unexplained-gap` `publish-lag` | [11](https://github.com/lexifina/luxembourg-law/compare/43901e17456d...241201c9076f) |
| [2026-11-27 05:02](checks/2026-11.md#lu-legilux-20261127t050235z) | legilux | 1031 | 0 | 12 | 0 | 48 (4) | changements constatés, signalés `unexplained-gap` `publish-lag` | [8](https://github.com/lexifina/luxembourg-law/compare/70f3ec56fc25...b6581543b0f1) |
| [2026-11-26 05:04](checks/2026-11.md#lu-legilux-20261126t050423z) | legilux | 1029 | 1 | 13 | 0 | 45 (4) | changements constatés, signalés `unexplained-gap` `publish-lag` | [8](https://github.com/lexifina/luxembourg-law/compare/2f2f7d98c37e...07a313d38c7e) |
| [2026-11-25 05:02](checks/2026-11.md#lu-legilux-20261125t050234z) | legilux | 1020 | 3 | 5 | 0 | 40 (3) | changements constatés, signalés `unexplained-gap` | [6](https://github.com/lexifina/luxembourg-law/compare/a07ee150b162...0486711b0744) |
| [2026-11-24 05:18](checks/2026-11.md#lu-legilux-20261124t051847z) | legilux | 1011 | 1 | 0 | 0 | 37 (2) | changements constatés, signalés `unexplained-gap` | — |
| [2026-11-23 16:12](checks/2026-11.md#lu-legilux-20261123t161238z) | legilux | 1026 | 2 | 0 | 0 | 36 (2) | changements constatés, signalés `unexplained-gap` `audit-disagrees` | [9](https://github.com/lexifina/luxembourg-law/compare/df1119d9139c...6a4f0ff1becf) |
| [2026-11-23 14:10](checks/2026-11.md#lu-legilux-20261123t141047z) | legilux | 6973 | 0 | 2 | 0 | 33 (0) | changements constatés `verify-differ` | [57](https://github.com/lexifina/luxembourg-law/compare/ec1d05af361c...078a31e2dfcc) |
| [2026-11-23 02:03](checks/2026-11.md#lu-legilux-20261123t020354z) | legilux | 4 | 0 | 0 | 0 | 50 (0) | aucun changement `publish-lag` | — |

## Vérifiez vous-même

```
python tools/checktrail.py                      # la dernière vérification de chaque source
python tools/checktrail.py --day 2026-11-23     # toutes les vérifications d’un jour
python tools/checktrail.py --act <id>           # quand un acte a été vu et publié
git log --grep='^Kind: check' --format='%ci %s'  # les vérifications dans l’historique
```

Seule la publication officielle fait foi ; les textes de ce dépôt sont des copies destinées à la lecture et à la recherche.
