# DA-14 — uzupełnienie preflight: historyczne źródła i blokady

2026-12-08. Punkt kontrolny 5bc4b2e65ad73f74b4564611a03a57ed051822f6. Odebrany blob szkicu 91ce6f379ea10f60b679b69cd49bfe84805edc3e bez zmian. Poprzedni raport integracyjny zachowany. Dodatkowa kontrola na migawce 4ac71ff32ea45365e98ba81164e9f0d955e77b3a (drzewo 052c5eeb1d860649d839ea3d5188d07950b62ba9, 7024 pozycje, bez obcięcia).

| Źródło | Blob | Wynik wyszukania |
|---|---|---|
| sources/pl/geometria_algebraiczna(1).tex | c5f95b2886cf1d27720af1cb501d85da04df4a9a | Wiersze 2464–2466 zapowiadają bazy Gröbnera; nie zawierają wskazanego lematu. Brak pozostałych trafień. |
| sources/pl/differential_geometry_and_topology/05-algebra-abstrakcyjna(2).tex | 2558bcd6ce5b11805f0e411806eba12d9f115665 | Brak trafień. |
| sources/pl/teoria modeli(1).tex | 1404a086bc3b251f265d5c4446b48ee12eba0662 | Brak trafień. |
| drafts/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex | be2c6dc74a77c5958f813b2b8f46c142f45676f7 | Brak trafień. |
| drafts/pl/algebraic_geometry/23-schematy-hilberta-i-quot.tex | 1ea1820d0509e6698f9c6d24161eb2278bea3f9c | Brak trafień. |
| sources/pl/teoria grafów i węzłów w topologii rozmaitości.tex | 61bf5ee92270f7ca9f3b10887d0f6d455d5bdbc6 | Brak trafień. |

Wyszukiwano Dickson, antyłańcuch, parami nieporównywalne, porządek współrzędnościowy, ideały jednomianowe, dobry quasi-porządek, podciąg niemalejący i Gröbner. Brak wcześniejszego wskazanego właściciela w tym zakresie. To kontrola celowana, nie pełne przeszukanie semantyczne.

Drzewo obejmuje 983 ścieżki .tex (971 różnych blobów), w tym 728 plików chapters/pl, 85 sources/pl, 37 drafts/pl oraz 26 shared/pl. Wyszukiwanie kodu przez dostępny interfejs GitHub obejmuje gałąź domyślną, nie przypięte drzewo ITER6. Interfejs odczytu nie obsługuje binarnych archiwów repozytorium. Próba odczytu ref przez git ls-remote w lokalnym środowisku zakończyła się błędem DNS (Could not resolve host: github.com). Nie ma checkoutu, a pojedyncze odczyty setek blobów przekraczają zakres tego odczytu. Nie nadano PASS pełnemu wyszukiwaniu.

Reprodukowalna komenda do wykonania w checkoutcie z dostępnym commitem (bez zmian źródeł):

```sh
git grep -n -i -E 'Dickson|Gr.bner|Groebner|antyłańcuch|antichain|nieporównywaln|porządek współrzędnościow|componentwise|jednomianow|monomial|well.quasi|quasi.porządek|podciąg niemalejący' 4ac71ff32ea45365e98ba81164e9f0d955e77b3a -- '*.tex'
```

Oczekiwane trafienia w samym DA-14 nie stanowią kolizji. Należy odczytać konteksty istotnych trafień, w szczególności odpowiedniki bez nazwy Dicksona, oraz rozstrzygnąć własność przed aktywacją. Migawkę należy porównać z bieżącym drzewem przed nadaniem statusu. Sam grep nie dowodzi pełnej równoważności semantycznej.

DA-13: run 48085685676 przeszedł z queued do in_progress podczas kontroli; ostatni odczyt in_progress, conclusion null, artefakty 0. Nie wykonano oględzin PDF. Nie uruchomiono kolejnego CI. Nie zmieniano aktywnego DA ani odebranego szkicu. Obie bramki integracji otwarte. Nie powtarzać audytów 2+1 i 1+1. Kolejny krok zależy od ukończenia istniejącego CI oraz pełnego wyszukania w checkoutcie.
