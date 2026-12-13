# AZ I — centralna rewalidacja zależności, partia 6

13.12.2026, PR #30. Przypięty head 99f3760e7bab7323830ad4d5a715c25f1e3dcc27, baza 2a8a9ad6b7217631b3b170b13121428ba4c35fc2. Nie ponawiano odebranej matematyki ani nie modyfikowano TeX.

## Zależności: 3/3 rozliczone

- AM2-17: 5507706c575403165fc160a952ad7afb9d95403a → 3340f8e0ef9d7b7dc83ae4425fbc0eafa6fb34e0. ma2:thm:schwarz: sformułowanie identyczne; AZ1-19 w.114, ciągłość drugich pochodnych obu rzeczywistych składowych. ma2:prop:second-chain: doprecyzowano typy p,h,k i wynik w L²(E;G), bez nowych hipotez. AZ1-19 w.204: rzeczywiste C², otwarte U,V, f(U)⊂V, E=F=R², G=R; PASS.
- AM2-30: 41c3fdc8c4243461c7390879b9b590f94d4c3e2c → 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb. ma2:eq:multiple-polar: wzór identyczny, doprecyzowano typy i mierzalność/całkowalność oraz pominiętą półoś. AZ1-19 w.746: rzeczywista mierzalna ograniczona funkcja v znikająca poza dyskiem, całkowalna; jakobian oraz wcześniejsza rewalidacja miar zgodne. PASS.
- AM2-19: bce44feeb5fff3640a7fc6fd72257a80d284d540 → c016a7c4af92e562c6342eb07da4f1d85dc66d78. ma2:thm:ascoli-compact: jawnie (K,d) niepusta zwarta przestrzeń metryczna, F Banacha nad R/C, C(K,F) z normą supremum, kwantyfikatory; równoważność zachowana. AZ1-20 w.1070 (R); AZ1-27 w.314 (C) i 887 (R³, zwarta sfera) — jednakowa jednostajna ciągłość, punktowo względna zwartość, niepuste K. Wszystkie trzy zastosowania PASS.

Odczytano stare i bieżące bloby wszystkich trzech AM2 i sześć miejsc zastosowań. Sprawdzono rzeczywiste SHA 26 różnych plików zależności na przypiętym head. AM1-30: istniejące rozliczenia w integration-preparation-01 AZ1-19/27 zachowane. AZ1-19/20: 2026-12-12-AZ1-measure-notation-local-acceptance.md, istniejąca lokalna rewalidacja aktualnych blobów. Bez nowych pełnych odczytów.

## Gotowość do formalnego zapisu

- AZ1-19: e64f9d0384b4c5d2e0fa493a7ce65878dfd1c5e5 → d08edb23eb4ac9f8a8e2568b3850f6473bad39bf; 14/14 dowodów, 16 jednostek formalnych, 24 grupy R3/S3, 950 aktualnych wierszy. Istniejące 2+1: 2026-12-11-AZ1-19-stabilization-01.md, stabilization-02.md, skeptical-01.md; delty miar i zależności rozliczone. E3: brak samodzielnych przykładów/grup przykładowych według integration-preparation-01; rachunki dowodowe objęte DG-01. 10/13 zależności identycznych, 3 rozliczone.
- AZ1-20: f6d5020713482d22259fcfd315407d11f3017ddf → 1393eb8b87ef2386463e5034baa3a3abf2ec9288; 15/15 dowodów, 18 jednostek formalnych, 27 grup R3/S3, 1292 wiersze. Pierwsza stabilizacja: 2026-12-12-AZ1-20-stabilization-01.md (11 niezmienionych dowodów) oraz targeted-stabilization-01.md (4 poprawione); druga stabilization-02.md; sceptical-acceptance.md. E3: grupa argumentacji w tekście o ostrości obu stałych Harnacka, historyczne wiersze 1154–1180, udokumentowane 1+1 w integration-preparation-01, stabilization-02 i sceptical-acceptance. 8/10 zależności identycznych, 2 rozliczone.
- AZ1-27: 36f80c73dc9607692892084528bd825f78ac022e (identyczny blob); 14/14 dowodów, 18 jednostek formalnych, 17 grup R3/S3, 1615 wierszy. 2026-12-11-AZ1-27-stabilization-1-03.md, stabilization-2-03.md (domknięcia partii 01–03 obu cykli), skeptical-01.md. E3: brak samodzielnych przykładów/grup według integration-preparation-01. 10/12 zależności identycznych, 2 rozliczone. Globalny właściciel równoważności zwartości i zwartości ciągowej pozostaje do koordynacji z GT, bez luki lokalnej.

CI na przypiętym head: 49083015826, 49083015873, 49083015852, 49083015790, 49083015792 — wszystkie success. Zachowano wcześniejszy wizualny odbiór PDF 364 stron z artefaktu 16645256999 na zgodnych wejściach kompilacji AZ I. Nie pobierano ponownie PDF, nie uruchamiano ręcznie CI.

**Stan zapisu:** próba atomowego zapisu obu wielomegabajtowych rejestrów i punktu wznowienia zakończyła się błędem transportu HTTP/2. Head pozostał niezmieniony. Ten raport zachowuje dowody, lecz sam nie zastępuje wpisów w rejestrach. Formalny stan zastany 7/28; po skutecznym zapisie trzech rozliczonych rozdziałów 10/28. Nie ponawiać ich matematyki.

Otwarte: zapis E3/DG-01/DK-01 AZ1-19/20/27, uzgodnienie istniejących audytów AZ1-01–18, pełna historia archiwalna/importerzy, polityka manifestu (generator obecnie nie obsługuje AZ1), wymagane automatyczne bramki i końcowy merge.

## Uzupełnienie zapisu

Błąd transportu obejścia: utworzono osobno oba pełne bloby rejestrów (M/DG/DK: 6a8b36aec64c68c011b5fb90bef3f285702273f0; E: 40ccdd11ec1a765d822280a70ae33300267b17dd), po czym włączono je razem z punktem wznowienia w jednym commicie. Stan formalny wynikający z nowych wpisów: 10/28, AZ1-19–28. Pozostałe 18 rozdziałów bez zmiany. Oczekuje odbiór automatycznych bramek nowego head.
