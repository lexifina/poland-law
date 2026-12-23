<!-- lawwatch: written from data/checks by the check trail; edit the records, not this page -->

# Monitorowanie: co jest czytane i co z tego wynika

[English](README.en.md)

Jak global-law monitoruje wszystkie państwa: [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). Ta strona robi to samo tylko dla jednego państwa (Polska): każde odczytanie oficjalnego źródła, kiedy nastąpiło i co z niego wynikło (akty dodane, zmienione i uchylone). Postać do odczytu maszynowego: [data/checks/](../data/checks/) (JSON Lines, schemat `lexifina-check/1`), w `git log` jako commity `Kind: check`, a miesiąc po miesiącu w [checks/](checks/).

**Ostatnie sprawdzenie:** 2026-12-23 06:04 UTC, Rejestr ELI Sejmu (Dziennik Ustaw, Monitor Polski): odczytano 3030 adresów; dodane 14, zmienione 45, uchylone 0; znaleziono zmiany; nieopublikowane 194, w tym bez podanej przyczyny 0. Oznaczenia: `verify-differ`.

## Źródła

| Źródło | Foldery | Jak często | Ostatnie udane sprawdzenie | Ostatni wynik | Stan |
| --- | --- | --- | --- | --- | --- |
| [Rejestr ELI Sejmu (Dziennik Ustaw, Monitor Polski)](https://api.sejm.gov.pl/eli) | `ustawa/`, `rozporzadzenie/`, `konstytucja/`, `monitor-polski/`, `…` | codziennie | 2026-12-23 06:04 UTC | znaleziono zmiany | śledzone |

## Ostatnie 30 dni

| Początek (UTC) | Źródło | Odczytano | Dodane | Zmienione | Uchylone | Nieopublikowane (bez przyczyny) | Wynik | Commity |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2026-12-23 05:08](checks/2026-12.md#pl-eli-sejm-20261223t050857z) | eli-sejm | 3030 | 14 | 45 | 0 | 194 (0) | znaleziono zmiany `verify-differ` | [43](https://github.com/lexifina/poland-law/compare/965805c16992...fc413705c4e2) |
| [2026-12-22 05:09](checks/2026-12.md#pl-eli-sejm-20261222t050912z) | eli-sejm | 3066 | 26 | 63 | 4 | 188 (0) | znaleziono zmiany `verify-differ` | [73](https://github.com/lexifina/poland-law/compare/6ef3b4ca36ba...6d72967964ee) |
| [2026-12-21 05:08](checks/2026-12.md#pl-eli-sejm-20261221t050856z) | eli-sejm | 2933 | 0 | 2 | 0 | 181 (0) | znaleziono zmiany `verify-differ` | [6](https://github.com/lexifina/poland-law/compare/bddd5e4b4513...bc85772a29b3) |
| [2026-12-20 16:47](checks/2026-12.md#pl-eli-sejm-20261220t164743z) | eli-sejm | 85 | 0 | 0 | 0 | 0 (0) | źródło nie odpowiedziało | — |
| [2026-12-20 12:13](checks/2026-12.md#pl-eli-sejm-20261220t121323z) | eli-sejm | 90 | 0 | 0 | 0 | 0 (0) | źródło nie odpowiedziało | — |
| [2026-12-20 09:03](checks/2026-12.md#pl-eli-sejm-20261220t090336z) | eli-sejm | 85 | 0 | 0 | 0 | 0 (0) | źródło nie odpowiedziało | — |
| [2026-12-20 05:08](checks/2026-12.md#pl-eli-sejm-20261220t050857z) | eli-sejm | 90 | 0 | 0 | 0 | 0 (0) | źródło nie odpowiedziało | — |
| [2026-12-19 05:09](checks/2026-12.md#pl-eli-sejm-20261219t050918z) | eli-sejm | 3041 | 20 | 58 | 2 | 181 (0) | znaleziono zmiany `verify-differ` | [60](https://github.com/lexifina/poland-law/compare/4d97c2eac7db...a7551380e730) |
| [2026-12-18 05:08](checks/2026-12.md#pl-eli-sejm-20261218t050858z) | eli-sejm | 3045 | 21 | 40 | 11 | 177 (0) | znaleziono zmiany `verify-differ` | [57](https://github.com/lexifina/poland-law/compare/8b6ae0f4b20e...7cbdd00611b9) |
| [2026-12-17 05:08](checks/2026-12.md#pl-eli-sejm-20261217t050845z) | eli-sejm | 3100 | 25 | 77 | 2 | 174 (0) | znaleziono zmiany `verify-differ` | [68](https://github.com/lexifina/poland-law/compare/01e427784670...643bca5ada60) |
| [2026-12-16 05:08](checks/2026-12.md#pl-eli-sejm-20261216t050859z) | eli-sejm | 3077 | 11 | 86 | 2 | 171 (0) | znaleziono zmiany `verify-differ` | [84](https://github.com/lexifina/poland-law/compare/4aa46d0f154a...933f2cfc46b3) |
| [2026-12-15 05:09](checks/2026-12.md#pl-eli-sejm-20261215t050959z) | eli-sejm | 2998 | 15 | 33 | 1 | 166 (0) | znaleziono zmiany `verify-differ` | [25](https://github.com/lexifina/poland-law/compare/ce27d766fc7e...e1aec77589e7) |
| [2026-12-14 05:10](checks/2026-12.md#pl-eli-sejm-20261214t051013z) | eli-sejm | 2928 | 0 | 0 | 0 | 157 (0) | znaleziono zmiany | [1](https://github.com/lexifina/poland-law/compare/eab86b981ba3...f0f0d82e4b8c) |
| [2026-12-13 05:08](checks/2026-12.md#pl-eli-sejm-20261213t050833z) | eli-sejm | 2922 | 0 | 0 | 0 | 158 (0) | znaleziono zmiany | [1](https://github.com/lexifina/poland-law/compare/4439a59e39ea...ce8602fe6e7c) |
| [2026-12-12 05:10](checks/2026-12.md#pl-eli-sejm-20261212t051035z) | eli-sejm | 3008 | 11 | 50 | 1 | 158 (0) | znaleziono zmiany `verify-differ` | [42](https://github.com/lexifina/poland-law/compare/049d739ed5fb...740aaf2a7e5f) |
| [2026-12-11 05:10](checks/2026-12.md#pl-eli-sejm-20261211t051036z) | eli-sejm | 3027 | 10 | 64 | 1 | 153 (0) | znaleziono zmiany `verify-differ` | [59](https://github.com/lexifina/poland-law/compare/331a32b5b562...0f107fda69ac) |
| [2026-12-10 05:10](checks/2026-12.md#pl-eli-sejm-20261210t051021z) | eli-sejm | 2985 | 0 | 0 | 0 | 150 (0) | znaleziono zmiany | [7](https://github.com/lexifina/poland-law/compare/45317eeb0dfb...761aa9b25f44) |
| [2026-12-09 15:09](checks/2026-12.md#pl-eli-sejm-20261209t150914z) | eli-sejm | 3098 | 30 | 71 | 2 | 154 (0) | znaleziono zmiany `verify-differ` | [70](https://github.com/lexifina/poland-law/compare/ed6ec71c5cf2...6a6a6cc4a374) |
| [2026-12-08 05:10](checks/2026-12.md#pl-eli-sejm-20261208t051030z) | eli-sejm | 2999 | 15 | 36 | 2 | 141 (0) | znaleziono zmiany `verify-differ` | [30](https://github.com/lexifina/poland-law/compare/3a6dea6c97ab...35274c0a5bf8) |
| [2026-12-07 05:12](checks/2026-12.md#pl-eli-sejm-20261207t051211z) | eli-sejm | 2928 | 0 | 0 | 0 | 134 (0) | bez zmian | — |
| [2026-12-06 05:18](checks/2026-12.md#pl-eli-sejm-20261206t051845z) | eli-sejm | 2928 | 0 | 1 | 0 | 134 (0) | znaleziono zmiany | [3](https://github.com/lexifina/poland-law/compare/133f221359ca...c20c6dc7dc33) |
| [2026-12-05 05:11](checks/2026-12.md#pl-eli-sejm-20261205t051149z) | eli-sejm | 3039 | 16 | 56 | 0 | 134 (0) | znaleziono zmiany `verify-differ` | [56](https://github.com/lexifina/poland-law/compare/10b8e398ceb9...c80e06e5a305) |
| [2026-12-04 05:11](checks/2026-12.md#pl-eli-sejm-20261204t051103z) | eli-sejm | 2953 | 10 | 7 | 3 | 130 (0) | znaleziono zmiany | [8](https://github.com/lexifina/poland-law/compare/0321bd95bbb2...ea2d72a3c67f) |
| [2026-12-03 05:11](checks/2026-12.md#pl-eli-sejm-20261203t051133z) | eli-sejm | 2969 | 9 | 19 | 0 | 121 (0) | znaleziono zmiany `verify-differ` | [25](https://github.com/lexifina/poland-law/compare/9640f3c69243...289e834c3361) |
| [2026-12-02 05:10](checks/2026-12.md#pl-eli-sejm-20261202t051015z) | eli-sejm | 3034 | 18 | 50 | 0 | 121 (0) | znaleziono zmiany | [56](https://github.com/lexifina/poland-law/compare/fae97b9aabad...171e7633dfb1) |
| [2026-12-01 05:10](checks/2026-12.md#pl-eli-sejm-20261201t051046z) | eli-sejm | 2990 | 14 | 29 | 1 | 117 (0) | znaleziono zmiany `verify-differ` | [30](https://github.com/lexifina/poland-law/compare/b0027a34f9bf...86d6623052aa) |
| [2026-11-30 05:10](checks/2026-11.md#pl-eli-sejm-20261130t051012z) | eli-sejm | 2930 | 0 | 0 | 0 | 115 (0) | znaleziono zmiany | [3](https://github.com/lexifina/poland-law/compare/b645b6387908...d992be7ef250) |
| [2026-11-29 05:10](checks/2026-11.md#pl-eli-sejm-20261129t051012z) | eli-sejm | 2931 | 0 | 1 | 0 | 117 (0) | znaleziono zmiany `verify-differ` | [5](https://github.com/lexifina/poland-law/compare/e884b4193dd6...e5ca494dcd93) |
| [2026-11-28 05:16](checks/2026-11.md#pl-eli-sejm-20261128t051640z) | eli-sejm | 2946 | 11 | 15 | 0 | 118 (0) | znaleziono zmiany `verify-differ` | [24](https://github.com/lexifina/poland-law/compare/5c187419f0f5...c8dff7bd270b) |
| [2026-11-27 05:10](checks/2026-11.md#pl-eli-sejm-20261127t051007z) | eli-sejm | 3010 | 11 | 39 | 2 | 117 (0) | znaleziono zmiany `verify-differ` | [37](https://github.com/lexifina/poland-law/compare/4ab3bd00aa24...fe9f07fa1c30) |
| [2026-11-26 05:11](checks/2026-11.md#pl-eli-sejm-20261126t051129z) | eli-sejm | 2979 | 10 | 26 | 0 | 113 (0) | znaleziono zmiany `verify-differ` | [26](https://github.com/lexifina/poland-law/compare/73ee9bb1b02f...8b8a2de3e7c1) |
| [2026-11-25 05:10](checks/2026-11.md#pl-eli-sejm-20261125t051022z) | eli-sejm | 3368 | 8 | 226 | 1 | 110 (0) | znaleziono zmiany `verify-differ` | [119](https://github.com/lexifina/poland-law/compare/db9494ec6e7c...80afa9f09d45) |
| [2026-11-24 05:27](checks/2026-11.md#pl-eli-sejm-20261124t052733z) | eli-sejm | 2962 | 6 | 25 | 0 | 110 (0) | znaleziono zmiany `verify-differ` | [20](https://github.com/lexifina/poland-law/compare/e0d48a2de46e...00ffa445ac51) |
| [2026-11-23 11:48](checks/2026-11.md#pl-eli-sejm-20261123t114843z) | eli-sejm | 3184 | 16 | 29 | 2 | 111 (0) | znaleziono zmiany `verify-differ` | — |
| [2026-11-23 11:21](checks/2026-11.md#pl-eli-sejm-20261123t112107z) | eli-sejm | 0 | 58 | 85 | 0 | 0 (0) | znaleziono zmiany | [143](https://github.com/lexifina/poland-law/compare/ed3c0d0c7674...31edb0d3fcd7) |

## Sprawdź sam

```
python tools/checktrail.py                      # ostatnie sprawdzenie każdego źródła
python tools/checktrail.py --day 2026-11-23     # wszystkie sprawdzenia jednego dnia
python tools/checktrail.py --act <id>           # kiedy akt został zauważony i opublikowany
git log --grep='^Kind: check' --format='%ci %s'  # sprawdzenia w historii
```

Moc prawną ma tylko oficjalna publikacja (Dziennik Ustaw, Monitor Polski); teksty w tym repozytorium są kopiami do czytania i wyszukiwania.
