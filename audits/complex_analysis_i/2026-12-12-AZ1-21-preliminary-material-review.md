# AZ1-21 — wstępny przegląd materiałowy, 12.12.2026

Zakres zatwierdzony w planie AZ I: funkcje subharmoniczne, pozycja drukowana 25 (ID AZ1-21). Odczyt po technicznym odbiorze AZ1-20 (commit 31335742e34857c57bdd630f59a55346e5b2e97e). Nie przejmujemy równoległego przydziału właściciela AZ I; niniejsza notatka jest materiałem do jego dalszej pracy, nie odbiorem ani aktywacją.

## Wzorzec dydaktyczny

Z. Błocki, Funkcje analityczne, 2007, §23, s. 71–74 (PDF 72–75 w numeracji od zera): https://gamma.im.uj.edu.pl/~blocki/publ/ln/fan_teor.pdf. Odczytano cztery strony. Rozliczyć porównanie harmoniczne, majorantę Poissona, lokalną nierówność średniej, zasadę maksimum, obwiednie półciągłe, działania i granice, logarytm modułu, kryterium klasyczne, całkowalność, regularizację, usuwalność izolowanej osobliwości i składanie z holomorficznym odwzorowaniem. Twierdzenie o trzech okręgach (ćwiczenie) uzgodnić z pozostałymi właścicielami przed ewentualnym dodaniem jako wynik; nowych przykładów nie dodawano.

## Zweryfikowane źródła i rozdzielenie własności

| Źródło | Blob | Własność / cel |
|---|---|---|
| AZ1-19 | e64f9d0384b4c5d2e0fa493a7ce65878dfd1c5e5 | az1:thm:harmonic-mean-value, az1:thm:harmonic-strong-maximum-minimum, az1:cor:harmonic-log-modulus |
| AZ1-20 | e78995fe186fc04dab41974f991d21060100fecf | az1:thm:disk-dirichlet, az1:thm:disk-poisson-representation |
| PDE-14 | 52e83d128c67c3d18228f7ffaff226cb6e81b941 | thm:pde14-sub-mean: klasyczne C^2, średnie sferyczne i kulowe; uwaga dystrybucyjna wprost pozostawia otwartą teorię wyróżnionego reprezentanta |
| DT-05 | c6c6a4acd43aa160438236599faceab0bbe95bad | def:dist-deriv20 |
| DT-07 | 3a7c49fb086bc2ff9da2e3e8923991fc1e294087 | thm:convolution-derivative21, def:mollifier21, thm:strong-mollification21 |
| ME-13 | 29a2ddd208d01b7a28d6fb8083b9cc0426d092c4 | thm:change-variables-13, ex:polar-13 |

PDE-14, DT-05, DT-07 i ME-13 mają identyczne bloby na odczytanych gałęziach AZ I i ITER6 (4/4). Archiwum zespolonych funkcji elementarnych, blob 521e6759d66da03ec403c7adf3875abc88ba1a58, nie zawiera wystąpień rdzenia „subharmonicz”. W wykazie szkiców AZ I nie ma jeszcze AZ1-21. Pełny semantyczny skan archiwów i globalnych importerów oraz kontrola aktualnych formalnych rejestrów pozostają otwarte.

## Proponowana kolejność w ramach zatwierdzonego zakresu

1. Definicja SH(U) z wartościami w R∪{-∞}, półciągłość z góry i warunek nieidentyczności z -∞ na każdej składowej; porównanie z harmonicznymi funkcjami na relatywnie zwartych obszarach. Majoranta Poissona na dysku przez malejącą aproksymację ciągłą danych brzegowych. Kryterium lokalnych średnich okręgowych, mocna zasada maksimum, harmoniczność przy subharmoniczności obu znaków.
2. Działania i granice: nieujemne kombinacje (0·u=0), maksimum skończone, złożenie z niemalejącą funkcją wypukłą z odpowiednim rozszerzeniem na -∞; log|f| z właściwym warunkiem nieidentycznego zerowania na każdej składowej, |f|^p dla p>0; p=0 jako odrębna konwencja. Malejące granice i regularyzowana obwiednia supremum rodziny lokalnie jednostajnie ograniczonej z góry. Nie całkować potencjalnie niemierzalnego punktowego supremum: użyć jego górnej obwiedni półciągłej, która jest mierzalna.
3. Średnie kołowe, lokalna całkowalność i monotoniczność średnich okręgowych; całki względem λ₁ i λ₂. Przy dowodzie całkowalności propagować lokalną całkowalność od punktów o skończonej wartości, nie zakładać skończoności u w dowolnym środku. Regularizacja radialnym nieujemnym jądrem gładkim o całce 1, gładkość i monotoniczność w parametrze, granica punktowa; osobno zbieżność lokalna w L¹.
4. Kryterium Δu≥0 w sensie dystrybucji. Dla funkcji C² zastosować istniejące PDE-14 zamiast powtarzać dowód średnich; kierunek odwrotny przez rozwinięcie średniej. Dla klasy L¹_loc uzyskać wyróżniony reprezentant: regularizacje gładkie są subharmoniczne dzięki nieujemności Δu. Monotoniczność średnich gładkich regularizacji daje monotoniczność radialnych uśrednień dla pierwotnej klasy przez lokalną zbieżność L¹ i całkowanie z ustalonym ograniczonym jądrem. Malejące gładkie regularizacje mają granicę subharmoniczną, równą u p.w. (lokalna zbieżność L¹ i podciąg). Jednoznaczność z granic średnich kołowych lub radialnych. Nie wolno przypisać nierówności punktowej arbitralnemu reprezentantowi L¹_loc. Sprawdzić również nieidentyczność z -∞ na każdej składowej.
5. Usuwalność izolowanej osobliwości przy ograniczeniu z góry, wartość przedłużenia jako limsup; składanie z niestałym na każdej składowej odwzorowaniem holomorficznym (poza punktami krytycznymi lokalny biholomorfizm, następnie przedłużenie). Dla odwzorowania stałego osobno rozpatrzyć skończoną wartość u w obrazie. Rozkład Riesza, potencjał logarytmiczny i funkcja Greena pozostają w AZ1-22.

## Stan

Wstępny przegląd źródłowy, nie pełne rozliczenie archiwów, formalnych statusów ani niezależny odbiór. Bez zmian TeX, nowych przykładów, CI/PDF i aktywacji. R3/S3 obowiązują od pierwszego sformułowania, bez awansów na podstawie planu. Następny krok dla właściciela AZ I: zakończyć kwerendę archiwów i zweryfikować pełne tezy wykorzystywanych wyników DT/ME, ustalić przydział AZ1-21, następnie utworzyć nieaktywny szkic sekcji 1–2.
