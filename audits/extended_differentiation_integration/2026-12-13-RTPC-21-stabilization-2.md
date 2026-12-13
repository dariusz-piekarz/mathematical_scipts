# RTPC-21 — drugi odczyt stabilizacyjny teorii (13.12.2026)

Kontynuacja po 434fb89c3d6e9ff102b545635c7e7751054ae179, raport 2026-12-13-RTPC-21-stabilization-1.md. Źródło db2855d8c06767f5417d700ec8db04f9208d5af4 zgodne z pierwszym odczytem; AGENTS oraz standardy odczytane. Porównano 12 blobów zależności z raportem poprzednim — 12/12 zgodne. Drugi odczyt dotyczy teorii, bez powtarzania pierwszego odbioru przykładów.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| def:riemann-lcs15a | PASS | PASS | P o dowolnych znacznikach, próg zależny od p i epsilon, jedna granica I dla wszystkich p; odwrócona orientacja i odcinek zdegenerowany. |
| Uwaga o topologii | PASS | PASS | Istnienie granic skalarnych nie implikuje istnienia reprezentanta w E; nie utożsamia się zbieżności z jednym ciągiem. |
| rtpc:lem:lcs-riemann-cauchy | PASS | PASS | Warunek Cauchy'ego konieczny bez zupełności; wystarczalność przez jeden ciąg w zupełnej ciągowo przestrzeni i granicę dla każdego P. |
| rtpc:cor:lcs-riemann-local | PASS | PASS | Podziały wspólnego dopełnienia mają tę samą średnicę ograniczoną przez delta i te same znaczniki; przypadki u=a, v=b oraz u=v. |
| thm:riemann-existence15a | PASS | PASS | Moduł p z ciągłości na zwartym kwadracie; oba podziały mają wspólne rozdrobnienie; długości sumują się do b-a; oszacowanie przenosi się na granicę. |
| prop:riemann-seminorm15a | PASS | PASS | Addytywność warunkowa na podprzedziałach; w zupełnej ciągowo przestrzeni orientacja z H(v)-H(u); seminorma ciągła, p∘f skalarna ciągła. |
| thm:riemann-functorial15a | PASS | PASS | T liniowe i ciągłe, sumy dokładnie komutują; granica w F jest obrazem istniejącej granicy, nie wymaga zupełności F. |
| cor:barycenter15a | PASS | PASS | Wypukła kombinacja o rzeczywistych współczynnikach także nad C, granica w domknięciu. |
| rtpc:thm:lcs-riemann-uniform | PASS | PASS | n dobierane osobno dla p i epsilon; następnie wspólne delta dla P,Q; oszacowanie granic sum nie wymaga ciągłości f_n ani f. |
| prop:completion-integral15a | PASS | PASS | Zanurzenie liniowe i homeomorfizm na obraz, nie wymaga domkniętości obrazu; wniosek z granicy należącej do j(E). |
| rtpc:prop:lcs-weak-riemann-representation | PASS | PASS | Ograniczenia funkcjonałów uzupełnienia należą do E'; rozdzielają punkty uzupełnienia; nie zakłada się przedłużania dowolnego funkcjonału dla tego kierunku. |
| thm:improper-lcs15a | PASS | PASS | Cauchy ciągu a+n, zbieżność dla wszystkich rzeczywistych R poprzez oszacowanie ogona, p ciągła. |
| thm:ftc-lcs15a | PASS | PASS | Rzeczywisty parametr także nad C; h obu znaków i jednostronne końce; skalarne FTC na częściach rzeczywistej i urojonej; separacja. |
| thm:parametric-integral15a | PASS | PASS | Wspólna zwartość prostokąta, ciągłość pochodnej częściowej w topologii E, oszacowanie jednostajne w t dla każdej seminormy, ciągłość F'. |
| thm:leibniz-moving15a | PASS | PASS | K zawiera granice także dla małych h; trzy składniki i znak minus dolnej granicy; przypadek równych i odwróconych granic, ciągłość składnika całkowego. |
| thm:higher-parametric15a | PASS | PASS | m i j całkowite; krok indukcyjny stosuje twierdzenie do ciągłej pochodnej rzędu j z ciągłą pochodną rzędu j+1. |
| thm:fubini-continuous15a | PASS | PASS | Obie całki wewnętrzne istnieją, funkcje A,B ciągłe; dwa odrębne oszacowania względem jednej sumy podwójnej; brak odwołania do mierzalności Bochnerowskiej. |
| thm:strong-operator-integral15a | PASS | PASS | Banach w X dla zasady jednostajnej ograniczoności, Banach w Y dla całek; liniowość i oszacowanie normy operatorowej, także X={0}. |
| Uwaga: granice zakresu | PASS | PASS | Nie wprowadza globalnej całki w dowolnej przestrzeni liniowo-topologicznej; rozróżnia ciągłość i mierzalność. |

Bez zmian treści. 19/19 jednostek teorii, 16/16 dowodów, R3/S3 w drugim odczycie PASS. Odbiór przykładów 4/4 z pierwszego odczytu pozostaje ważny na niezmienionym blobie, bez ponawiania. Wprowadzenie i odsyłacze zgodne z poprzednim raportem (45 wystąpień, 22 etykiety, źródłowo; nie produkcyjny resolver). Nie zmieniano RTPC-20. Następnie odrębny sceptyczny odbiór 23 jednostek (19 teorii i 4 przykładów), bez ponownego liczenia zgodnych rachunków. Formalne DG-01/E3 oraz technika pozostają otwarte.
