# DA-16 — przegląd materiałowy i szkic 01

2026-12-09. Podstawa odczytu ce5469fa29b53bb7d61d3be27528f13f2a499953; przed zapisem sprawdzono aktualną głowę ecac1d6711052d264fdab72b0dd3b6079dcf1cc0, brak istniejącego DA-16 i zgodność czterech blobów. DA-owner przechodzi do DA-16 na polecenie użytkownika. Globalny routing, resolver i aplikacja odrębne; nie ponawiamy DA-01–15.

## Własność
- DA-05: klasyczna PV, macierz fundamentalna, grupy i odpowiedniość Galois; etykiety aa:def:pv-fundamental, aa:tw:pv-correspondence.
- DA-12: topologia Kolchina dla jednej derywacji; DA-14: rodzina komutujących derywacji, pierścień wielomianów i ewaluacja. DA-16 rozszerza zastosowanie do grup macierzowych, nie powtarza teorii tych rozdziałów.
- DA-15: moduły różniczkowe dla jednej derywacji i klasyczna rekonstrukcja; nie jest konieczną zależnością pierwszego szkicu. Parametryczna rekonstrukcja poza zakresem podstawowym.
- DA-18: pełna teoria ciał różniczkowo domkniętych pozostaje jej własnością; DA-16 podaje wyłącznie warunek egzystencjalny potrzebny w twierdzeniu PPV.
- DA-17: rozszerzenia silnie normalne; DA-19: eliminacja różniczkowa. Nie rozwijamy ich tutaj.

Przypięte bloby:
- chapters/pl/differential_algebra/05-rozszerzenia-picarda-vessiota-i-rozniczkowa-teoria-galois.tex: 727df7ec9ed0345022bdb511849dd683b7688179
- chapters/pl/differential_algebra/12-rozniczkowa-geometria-algebraiczna-i-topologia-kolchina.tex: 145a959374721b5f81ff33cd1ec6c51665337f76
- chapters/pl/differential_algebra/14-rownania-rozniczkowe-czastkowe-w-ujeciu-algebraicznym.tex: 582c2304bcf8d70dad3f10eec2190fd030b99969
- chapters/pl/differential_algebra/15-moduly-rozniczkowe-i-kategorie-tannakowskie.tex: 731a90da73c6ae9a997c0fe4d2cdc50ae87790c5

Przejrzano nazwy aktywnych i archiwalnych plików w pełnym drzewie oraz treść celowanych źródeł DA-05/12/14/15 i archiwów sources/pl/differential_geometry_and_topology/05-algebra-abstrakcyjna(2).tex, sources/pl/geometria_algebraiczna(1).tex (brak trafień PPV/Cassidy/Kolchin w obu archiwach). Brak lokalnego checkoutu i pełnego grep treści wszystkich archiwalnych blobów: własność DA-16 wstępna, formalna kontrola przed integracją otwarta.

## Źródło i plan
Cassidy–Singer, Galois theory of parameterized differential equations and linear differential algebraic groups, https://singer.math.ncsu.edu/papers/2New_Cassidy_Singer.pdf, tw. 3.5 i stw. 3.6, s. 122–123, def. 3.8 i stw. 3.9, s. 123. Sprawdzono obrazy obu stron. W tw. 3.5(4) drukowana końcówka Gal(F/K) zamiast Gal(K/F) jest niespójna z kierunkiem rozszerzenia; w szkicu użyto odpowiedniości z właściwą podgrupą stabilizującą F.

Plan pięciu sekcji: (1) D0, Pi, C0 i C, warunek domknięcia; (2) rozszerzenie PPV i wierna reprezentacja; (3) topologia Kolchina dla grup, twierdzenie główne; (4) podrozszerzenie klasyczne PV, ograniczenie grupy i domknięcie Zariskiego (stw. 3.6); (5) pełna całkowalność, warunki kompatybilności, grupy stałych (def. 3.8/stw. 3.9). Wyniki głębokie jawnie przytaczane, elementarne przejścia dowodzone lokalnie. Propozycje przykładów do uzgodnienia: D0 y=t y (grupa niepełna w topologii Zariskiego tylko w sensie właściwej podgrupy, gęsta Zariskiego), D0 y=(t/x)y (przeszkoda pełnej całkowalności); nie wstawiono nowych przykładów.

## Stan szkicu
drafts/pl/differential_algebra/16-parametryczna-teoria-picarda-vessiota.tex: 3/5 sekcji wstępnie napisane, 7 różnych etykiet, 6 wystąpień odsyłaczy, 5 różnych celów, zbilansowane środowiska; 2 bloki dowodu i 1 twierdzenie jawnie zewnętrzne. Odsyłacze zlokalizowane w odczytanych źródłach. R3/S3 uwzględnione przy pisaniu, bez odrębnego odbioru. Nie dodano przykładów bez zgody. Pozostałe dwie sekcje, audyt naprawczy, stabilizacja 2+1 teorii, odbiór przykładów po uzgodnieniu, DK-01, E3/DG-01 oraz CI/PDF otwarte. Nie zmieniano aktywnych źródeł, entrypointu, manifestu, rejestrów i inwentaryzacji aktywnej książki (15 rozdziałów). Nie uruchomiono CLI ani CI.

Następnie: napisać sekcje 4–5 i wykonać kontrolę strukturalną pełnego szkicu.
