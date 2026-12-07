# AL — globalny audyt zależności dowodowych, partia AL-06–10 (07.12.2026)

Migawka cc820f9d5a06b3b3497894a6f8eefcdc49200c93. Przed zapisem potwierdzono tożsamość blobów pięciu rozdziałów AL i dwóch zewnętrznych rozdziałów AA-18/DG-03 na cc820f9d5a06b3b3497894a6f8eefcdc49200c93. Bez ponownego audytu matematycznego dowodów i przykładów.

| Rozdział | Dowody | Zwykłe odsyłacze w dowodach | Braki / do przodu |
|---|---:|---:|---:|
| AL-06 | 11 | 9 | 0 / 0 |
| AL-07 | 20 | 20 | 0 / 0 |
| AL-08 | 14 | 11 | 0 / 0 |
| AL-09 | 14 | 23 | 0 / 0 |
| AL-10 | 24 | 30 | 0 / 0 |
| Razem | 83 | 93 | 0 / 0 |

Skan środowisk proof bez komentarzy, z pozycjami etykiet w AL-01–10. Dodatkowa kontrola bezpośrednio przylegających dowodów i twierdzeń nie wykazała odwołań do własnej etykiety; nie jest to dowód braku wszystkich zależności niejawnych. Nie znaleziono atlasref wewnątrz dowodów tej partii.

## Kolejność i nakładanie wyników

- AL-06: wyznacznik zdefiniowany przez sumę permutacyjną; dowody własności nie wymagają AL-08. AL-08, cor:lin8-wyznacznik-alt, interpretuje wyznacznik jako generator jednowymiarowej przestrzeni form najwyższego stopnia. Wniosek wykorzystuje nową teorię, nie stanowi cyklu z AL-06.
- AL-07: baza dualna, anihilatory, bidualność i ślad poprzedzają zastosowania w AL-08–10. AL-08 i AL-09: cor:lin8-polaryzacja-dwu odtwarza daną symetryczną formę dwuliniową z jej przekątnej, a prop:lin9-polaryzacja rozpoczyna od abstrakcyjnie zdefiniowanej formy kwadratowej, wykazuje własności jej polaryzacji i izomorfizm przestrzeni form w charakterystyce różnej od 2. Konwencje są zgodne: dla q(v)=b(v,v) mamy b_q=2b. Zachować oba wyniki.
- AL-08 → AL-10: jedyne odwołanie do przodu znajduje się we wstępie (wiersz 19) i jawnie nie zakłada istnienia iloczynu tensorowego. AL-10 korzysta z uprzednio zdefiniowanej wieloliniowości. Brak cyklu dowodowego w tej parze.
- AL-10/AA-18: własność uniwersalna modułów jest ogólniejsza, a prawostronna dokładność różni się od dokładności nad ciałem. Twierdzenie thm:lin10-baza oraz aa:st:tensor-vspace-dimension mają jednak równoważne tezy w wymiarze skończonym. Kandydat do uzgodnienia właściciela AL-10 i skrócenia powtórzenia w AA-18, z zachowaniem etykiet; obecnie istnieją wzajemne odsyłacze tematyczne i samodzielne dowody.
- AL-10/DG-03: thm:lin10-istnienie i thm:tensor-istnienie powtarzają konstrukcję przez wolną przestrzeń i iloraz; ponadto thm:lin10-baza/thm:baza-tensorowa oraz wynik AL-10 o operatorach skończonego rzędu/thm:tensor-hom i twierdzenia o iloczynie odwzorowań mają wspólny zakres skończenie wymiarowy. AL-10 jest kandydatem na właściciela ogólnej teorii, DG-03 powinien zachować zastosowania do wiązek, transformacji współrzędnych i geometrii. Nie usuwać dowodów ani etykiet bez osobnego audytu skutków dla DG i AA. Odsyłacze AL–DG są tematyczne, dowody konstrukcji niezależne.

TeX niezmieniony. Jawna kontrola dowodowa AL-01–10: 10/27, 165 środowisk proof, 175 zwykłych odsyłaczy. Niejawne zależności, decyzje o duplikatach między skryptami i dalsze rozdziały otwarte. E3/DG-01 pozostają 27/27. Pełna aplikacja nie jest odbierana w tym kroku.
