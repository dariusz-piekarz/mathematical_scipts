# GRTOP-08: audyt naprawczy szkicu

- Wejście: commit 8d2401cc58c1034a040d7c9dd054c88c335b3ef3 na draft/grtop-08-rozszerzenia; blob f7fc9ce1f60d0ab6e3768b92abc22de8a7837820.
- Zależności: GRTOP-03, blob 249306a5db8fd10e5b9928f0481bc92c5e200ddf (iloraz, projekcja, twierdzenie o izomorfizmie i przykład R/Z); GRTOP-07, blob 69bc97f8521e057bf33d00288102743a8cb848d7 (model afiniczny); AA-06, blob 242cf74952e18a854a7fc226c46c485eacd11b2d (właściciel wersji algebraicznej).
- Zakres: cała treść, w. 1–229, w tym 5 jednostek formalnych, oba przykłady i przejścia. Nieprzejrzany zakres merytoryczny: brak. Poniższe statusy dotyczą odczytu naprawczego, nie formalnego E3/DG-01 ani DK-01.

| Jednostka | R3 | S3 | Wynik / wymagana poprawka |
| --- | --- | --- | --- |
| Wprowadzenie (4–17) | Bez defektu | Defekt | Przy pierwszym użyciu objaśnić sprzężenie i odsyłać do AA-06 bez użycia jeszcze niezdefiniowanego „rozszczepienia”. |
| Rozszerzenie (21–42) | Bez defektu | Defekt | Najpierw zdefiniować sekcję jako prawą odwrotność ustalonego p. Rozdzielić warunki ciągłości i homomorficzności. Objaśnić skrajne strzałki oraz id_Q jako identyczność. Obecne zdanie „s z tą równością” może dziedziczyć poprzednie wymaganie homomorficzności. |
| Iloraz i konstrukcja odwrotna (44–54) | Bez defektu | Bez defektu | Jądro jest normalne i domknięte dzięki własności Hausdorffa Q; GRTOP-03 stosuje się do otwartego p na obraz równy Q. W drugą stronę normalność i domkniętość N dostarczają grupy Hausdorffa, projekcja jest otwarta. |
| Współrzędne z sekcji i komentarz (56–90) | Bez defektu | Bez defektu | Sprawdzono obie kompozycje i ciągłość odwrotności po zawężeniu przeciwdziedziny do i(N). Nie użyto s(e_Q)=e_G ani homomorficzności. |
| Ciągłe działanie (94–105) | Bez defektu | Bez defektu | Typy argumentów i wspólna ciągłość są jawne. Każde ograniczenie α_q jest homeomorfizmem, bo zarówno ono, jak i α_{q⁻¹}, są ciągłe przez ustalenie pierwszej zmiennej. Nie potrzeba dodatkowej topologii na zbiorze automorfizmów. |
| Konstrukcja iloczynu półprostego (107–146) | Defekt uzasadnienia | Defekt | Ustalenie kontekstu: jawnie wskazać grupy N,Q i typy i,p,s przed użyciem wzorów. Dopisać pominięte sprawdzenia dwustronnej jedynki, homomorficzności i oraz ciągłości i,p w topologii produktu. Łączność i obie strony wzoru na odwrotność przeliczone: obie współrzędne się zgadzają. Iloczyn prosty przy działaniu trywialnym jest zgodny z regułą. |
| Postać rozszerzenia rozszczepionego (148–186) | Bez defektu | Defekt | W tezie jawnie określić α(q,n)=α_q(n) oraz powtórzyć znaczenie i⁻¹ na obrazie i. W dowodzie nazwać użycie zachowania mnożenia przez sprzężenie i odróżnić ciągłość do G od ciągłości do i(N). Dobre określenie wynika z normalności, prawa działania z homomorficzności s; sprawdzony rachunek Θ daje tę samą kolejność czynników. |
| Grupa afiniczna (190–206) | Bez defektu | Defekt | Na początku nazwać G i oba czynniki z ich grupami oraz topologiami, związać b,c,a,t przy prawie mnożenia. Sprawdzono: (0,a)(b,1)=(ab,a), po domnożeniu przez (0,a⁻¹) otrzymujemy (ab,1); konkretny rachunek dla 2 i 1 daje różne iloczyny (2,2), (1,2). Oba czynniki z osobna są przemienne. |
| Iloraz R/Z i puenta (208–229) | Defekt definicyjny | Defekt | Wprowadzić lokalną sekcję jako mapę s_U:U→G dla otwartego U⊆Q z p∘s_U równym włączeniu U↪Q. Odróżnić restrykcję p do I od jej zawężenia przeciwdziedziny do p(I), jawnie ustalić topologie i zero ilorazu. Lokalna odwracalność działa, bo różnica punktów I jest w (−1,1), a p jest otwarta. ξ ma dokładnie rząd 2, więc homomorfizm do grupy addytywnej R musi wysłać ξ w 0 i nie może być sekcją. |

Próby brzegowe: N lub Q trywialna nie psuje dowodów; brak homomorficzności s nie psuje wzoru na odwrotność Θ, ale nie pozwala zastąpić s(q)s(r) przez s(qr). Otwartość p jest używana do identyfikacji ilorazu i nie została ukryta w tezie o współrzędnych.

Nie stwierdzono fałszywych twierdzeń ani błędnych rachunków. W przykładzie R/Z tekst dowodzi braku globalnej sekcji homomorficznej, nawet nieciągłej. Nie dowodzi braku globalnej sekcji jedynie ciągłej; nie należy przypisywać mu tej silniejszej tezy. Opcjonalne pogłębienie, poza poprawkami: krótki argument ze spójności R oraz niespójności Z×(R/Z) po stwierdzeniu o współrzędnych. Dopisanie silniejszej tezy nie jest warunkiem naprawy.

Sprawdzono sześć lokalnych użyć odsyłaczy i jeden kwalifikowany cel AA-06 na przypiętych źródłach. Nie zmieniano TeX, aktywnego spisu, manifestów ani PR #83; próbny PDF 64 strony z etapu szkicu nie był ponawiany. Następnie: naprawić wskazane miejsca bez rozszerzania zakresu, potem wspólny E3/DG-01.


## Poprawki i odczyt zmienionych fragmentów

Blob po poprawkach: `53a50b92adbf4cb36ef50e3f0965e144b9a9208d`. Wprowadzono definicję sprzężenia, uporządkowano globalną i lokalną sekcję, zapisano typy map i rolę skrajnych strzałek. W konstrukcji iloczynu półprostego uzupełniono dwustronną jedynkę, homomorficzność włączenia i sekcji oraz ciągłość map strukturalnych. W twierdzeniu o rozszczepieniu sprawdzono typ i dobre określenie działania, a w przykładach doprecyzowano grupy, topologie, zera i zawężenie przeciwdziedziny projekcji. W przykładzie R/Z nie rozszerzono tezy o brak dowolnej sekcji ciągłej.

Jednorazowy odczyt zmienionych miejsc potwierdził usunięcie luk z tabeli. Nie ponawiano rachunków przykładów na niezmienionych danych. Zachowano wszystkie etykiety, odsyłacze i środowiska. Próbny skład 01–08 (tymczasowy plik główny, bez zmian w spisie i manifestach): 65 stron, po ustabilizowaniu odsyłaczy bez ostrzeżeń o nierozwiązanych lub wielokrotnie zdefiniowanych etykietach i bez przepełnień. Następnie: wspólny E3/DG-01. Bez formalnego odbioru lub scalenia.
