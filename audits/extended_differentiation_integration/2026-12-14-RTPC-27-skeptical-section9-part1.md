# RTPC-27 — sceptyczny odbiór sekcji 9, partia 1 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14; podstawa ITER6 eda081524b3c2e5f2345677a2951de081ccf5ef7; źródło 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77, wiersze 4239–4607. Raport zakresu 456a2416bb14882b3ceaf31b67552544abd76bdf, naprawa 3ae40606d66fc4d991095e3a8b83082518c0de07, pierwsza stabilizacja 586588c334b5e6efc498d9abe0d76e1986447f37, druga stabilizacja 12aa1fa73354b031e6fa7de47a4a75b22cb312cf, poprzedni punkt wznowienia 06ee13d6d1ef2cf6472c2a8b41a0d584f4159724. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c; bloby standardów i planu zgodne. Aktualny blob identyczny z drugą stabilizacją.

| Jednostka | R3 | S3 | Sceptyczny odbiór |
|---|---|---|---|
| thm:gelfand-fubini15b | PASS | PASS | PASS (2+1) |
| thm:dunford-fubini15b | PASS | PASS | PASS (2+1) |
| thm:pettis-fubini15b | PASS | PASS | PASS (2+1) |
| Wprowadzenie | PASS | PASS | PASS (bez dodatkowej jednostki licznikowej) |

Wprowadzenie: uzupełnienie miary produktowej nie gwarantuje mierzalności przekrojów w każdym punkcie. Dla silnej mierzalności wystarczają przeliczalnie liczne zbiory poziomicowe aproksymacji i jeden zbiór zerowy, a wynik o przekrojach w uzupełnieniu daje wspólne zbiory wyjątkowe. Całkowalność normy daje całkowalność norm przekrojów prawie wszędzie. Dla słabych całek nie wolno sumować nieprzeliczalnie wielu zbiorów zerowych; wspólne wyjątki dla całkowalności wektorowych przekrojów są hipotezą, a nie skutkiem samej całkowalności na produkcie.

Gelfand: dla ustalonego y i B skalarna ewaluacja z mnożnikiem charakterystycznym jest mierzalna w uzupełnieniu i całkowalna. Skończoność miar implikuje sigma-skończoność, zupełność czynników zapewnia zastosowanie twierdzenia ME-12 o uzupełnieniu. Funkcja H_B jest określona na całej dziedzinie przez całki przekrojów poza N_S i zero na N_S. Dla danego y zgodność z mierzalną funkcją p_{y,B} poza sumą dwóch zbiorów zerowych oraz zupełność miary dają mierzalność ewaluacji. Nie potrzeba ujednolicania N_y względem y lub B. Całkowalność modułu wynika z nierówności trójkąta i Tonellego. Skalarne Fubini dla iloczynu dwóch funkcji charakterystycznych daje równość wartości na każdym y i dowolnym A. Dla drugiego kierunku osobno uzasadniono mierzalność, oszacowanie i równość. Rozdzielanie funkcjonałów przez ewaluacje daje równość w Y'. Puste zbiory i zerowe miary nie stanowią wyjątków.

Dunford: kanoniczne zanurzenie J_X daje funkcję h o wartościach w X''; przestrzeń testująca X' jest Banachem, a ewaluacje h na X' są dokładnie skalaryzacjami f. Całkowalność Gelfanda h zachodzi na produkcie oraz na przekrojach poza tymi samymi zbiorami wyjątkowymi. Na każdym C całki Gelfanda h i Dunforda f są identyczne przez wartości na wszystkich x'. Funkcje U_B,V_A identyfikują się punktowo z funkcjami przekrojowymi Gelfanda, także na wyjątkach przez definicję zerową. Nie wyciąga się nieuzasadnionej konkluzji o całkowalności Dunforda U_B,V_A względem X'''.

Pettis: hipotezy na produkcie i przekrojach implikują Dunforda z tymi samymi zbiorami wyjątkowymi. J_X∘F_B=U_B i J_X∘L_A=V_A również na wyjątkach. Całkowalność Gelfanda funkcji zanurzonych daje mierzalność i całkowalność wszystkich skalaryzacji F_B,L_A, lecz sama nie zapewnia Pettisa. Dla każdego C∈Σ stosuje się twierdzenie Dunforda do C×B, uzyskując D_C(F_B)=D_{C×B}(f) w J_X(X), z całkowalności Pettisa na produkcie. Dla każdego D∈𝒯 identyczny rachunek rozpisano dla A×D i L_A. Warunek reprezentacji dotyczy wszystkich zbiorów mierzalnych, nie tylko S,T. Różnowartościowość J_X daje obie równości w X. Typy i kwantyfikatory zgodne. Bez nowych defektów.

Zależności zgodne: ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f, RTPC-24 46d373f8d6d110f224173456cf8a666173ca177d, RTPC-25 88cbd3ebd86ad248036ba46e53c5c93a6ec53868, RTPC-26 e1ffa1d80de8b2ad35a55ed10821a7b672377bc7. 7/7 różnych jawnych celów odsyłaczy rozpoznano źródłowo na podstawie bieżącego tekstu i zgodnych wcześniejszych odczytów, dwa lokalne. Trzy etykiety, trzy dowody, stos środowisk zbilansowany.

Po scaleniu PR #64 porównano rzeczywiste wpisy RTPC-27 w czterech rejestrach z poprzednim punktem 284d046902d9fa0f387489f111aa88d90ce5ef22: 4/4 identyczne. Nowe bloby: audit_registry 9dbada8acba2b109fcdad57173e10970aca1b71e, global_library_inventory 35e5d42e78ea51bc7b4947aed52ad4551e6b40ff, example_detail_audit 9772e79bc10839f997ac985e70fe7e439f6e6f30, global_detail_audit 2fc67284498e751d8328cb576f2cbe827bf929e8. M/E linked, CI/PDF unknown, E0, M in_progress. Inwentaryzacja nadal zawiera historyczny blob źródła. Nie zmieniano rejestrów. Bez zmian źródła, przykładów, wykonawczego resolvera i CI/PDF. Formalne E3/DG-01 otwarte.

Sekcja 9 partia 1: 3/3 jednostki i 3/3 dowody; sekcja 9 ogółem 3/10 jednostek, 3/7 dowodów. Sceptyczny odbiór RTPC-27: 53/60 jednostek, 44/49 teorii, 35/39 dowodów, 9/11 formalnych przykładów. Sekcje 1–8 zakończone.

**RTPC-27 — Następnie:** sceptyczny odbiór sekcji 9, partia 2 — jednostronne twierdzenie Fubiniego, całka Birkhoffa przy ośrodkowości oraz warunki na przekroje dla słabych całek w ośrodkowych przestrzeniach. Trzy jednostki i dwa dowody. Bez ponawiania sekcji 1–8 i partii 1.
