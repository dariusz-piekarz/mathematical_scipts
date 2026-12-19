# ALG-19 — druga czysta lokalna stabilizacja po E3/DG-01

Data: 2026-12-05. Źródło: `drafts/pl/algebraic_geometry/19-odmiany-abelowe-jakobiany-izogenie-polaryzacje.tex`. Blob `1fd41293caa8024a513e6275efa6aa979bbc5403`. Zależność: `chapters/pl/algebraic_geometry/15-dywizory-weila-i-cartiera-grupy-picarda.tex`, blob `5a42d552294d3f1057a226698d576a5c1132b152`. Obie wersje identyczne z pierwszą lokalną stabilizacją (ccb393a).

## Odczyt i wynik

- ga:ex:abelian-picard-infinitesimal — PASS. Ponownie sprawdzono pełną konstrukcję: z warunku kocyklu wynikają zgodność funkcji przejścia i ich odwracalność; przekształcenie przez h_i^{-1} i h_j prowadzi dokładnie do a_ij+b_j-b_i. Przy a_ij=b_i-b_j funkcje przejścia stają się jedynkami. Odwrotna implikacja nie zakłada szczególnej postaci dowolnego izomorfizmu wiązek: wynika z identyfikacji jądra ograniczenia Picarda z H^1(O_A). Acykliczność afinicznych przecięć zapewnia, że kocykl opisuje rzeczywistą klasę kohomologii, również przy charakterystyce 2. Kontrola pomocnicza w arytmetyce liczb dualnych nad F_2,F_3,F_5,F_7: 503 rachunków zmiany trywializacji, bez rozbieżności.
- ga:ex:abelian-complex-elliptic-lattice — PASS. Warunek Im(tau)>0 gwarantuje bazę rzeczywistą 1,tau. Dodatkowe składniki przy zmianie reprezentantów w wyrażeniu ad-bc są wielokrotnościami n, co zachowuje wartość parowania. Biliniowość i alternowanie wynikają bezpośrednio z wyznacznika. Jeżeli parowanie z każdą klasą wynosi 1, to w szczególności z 1/n i tau/n, stąd a=b=0 modulo n; dzięki alternowaniu także drugi radykał jest zerowy. Grupa charakterów ma n^2 elementów, więc parowanie jest doskonałe; argument obejmuje n=1. Kontrola pomocnicza dla n=1,...,12: 16250 rachunków zmiany reprezentantów, bez rozbieżności. Kontrola skończona jest tylko sprawdzeniem rachunków, nie zastępuje ogólnego dowodu.

## Status

Oba przykłady 2/2; brak zmian TeX. 111 unikalnych etykiet, 46 lokalnych odsyłaczy rozwiązywalnych bez odwołań wprzód, środowiska poprawnie zagnieżdżone. Pozostałe 15 przykładów i 53 dowody nie były ponownie audytowane. Formalne E3/DG-01, integracja, CI i PDF pozostają otwarte. Następnie odrębne lokalne potwierdzenie sceptyczne obu przykładów.
