# AZ I — korekta notacji miar na okręgach

12.12.2026. HEAD wejściowy ab7a35b98f52daafa8f72ee6ffe63cf3278aa5ab.

Przejrzano 24/24 aktywne rozdziały pod kątem deklaracji i użycia m oraz sigma w kontekście miar. Trafienia dotyczące miary okręgowej: AZ1-19 i AZ1-20. Nie jest to pełny audyt wszystkich wystąpień wszystkich symboli miar ani wszystkich archiwów.

- AZ1-19, blob wejściowy e64f9d0384b4c5d2e0fa493a7ce65878dfd1c5e5: zastąpiono lokalną sigma jawną definicją znormalizowanej miary okręgowej jako obrazu λ₁/(2π), z dopełnieniem. Długość łuku pozostaje 2πr razy miara probabilistyczna. Uzasadnienie pierwszej równości średnich odczytano lokalnie; nie zmieniono wartości żadnej średniej ani hipotez. 
- AZ1-20, blob wejściowy e78995fe186fc04dab41974f991d21060100fecf: 51 wystąpień m/dm zastąpiono jednoznacznym symbolem μ_T i jego różniczką. Zachowano normalizację, czynniki 2π, przestrzenie L∞, relację prawie wszędzie oraz wzory Poissona/Schwarza/Cayleya. Dodano jawny odsyłacz do AZ1-19 i wzór miary obrazowej. Indeks m_0 w oszacowaniu pochodnych zachowano.
- Źródła robocze AZ1-19/20 przed zmianą identyczne z aktywnymi (potwierdzono bloby); zapis obu kopii atomowo. Wszystkie etykiety identyczne. Nowe oznaczenie μ_C jest konwencją AZ, nie zmianą globalnej definicji λ_n. Ciągłe całki Riemanna w AZ1-19 pozostają poprawne; w całce po nowo zdefiniowanej mierze zapisano dλ₁.

Bez ponawiania pełnych audytów matematycznych; zakres korekty notacyjnej wymaga lokalnej rewalidacji zmienionych fragmentów i technicznego CI/PDF. Nie nadano nowych statusów formalnych. Pełny skan pozostałych symboli miar i archiwów nadal otwarty. AZ1-21 bez zmian.
