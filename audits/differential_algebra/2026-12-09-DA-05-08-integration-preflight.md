# DA-05–08 — przygotowanie integracji

2026-12-09. Baza ITER6 490f9b5415b65fc2d73ae8c44f808356863a602f, kandydat 3586bf4c1b49a8e70d69bed68163052bd49396f0, wspólna baza 05be9ceb17eb7afe7971472ef86d4dbd4b0d15d7. 48 równoległych commitów zachowanych dzięki użyciu aktualnego drzewa ITER6. Cztery źródła na ITER6 identyczne z historycznymi odebranymi blobami. Sekwencje etykiet i środowisk identyczne. Manifest: stare SHA256 i rozmiary zweryfikowane, nowe obliczone z treści UTF-8. Rejestry M/E i inwentaryzacja: zmieniono jedynie cztery wpisy DA, zachowano historyczne reviewed_blob, E3/DG-01, dowody i CI/PDF. Plan scalono przez dołączenie niezależnego przyrostu. Bez ponawiania dowodów.

- chapters/pl/differential_algebra/05-rozszerzenia-picarda-vessiota-i-rozniczkowa-teoria-galois.tex: SHA256 035bb7be45bf749966ef75b8a9e1ecebfcaedda16b9759a8820f137209b4adc9; 31418 B
- chapters/pl/differential_algebra/06-algorytmy-rischa-i-kovacica.tex: SHA256 8f011425b128160feabeadaa4401da2c1dfa2a1b5402ac7df0b5d4dbc6b9dc4b; 32690 B
- chapters/pl/differential_algebra/07-wymierna-galaz-kovacica-dla-potencjalow-wymiernych.tex: SHA256 f3215aa55048f107b08a1463a5708e83da7ac5a0b424ea7e185606bd226f4e9d; 25710 B
- chapters/pl/differential_algebra/08-kwadratowy-przypadek-algorytmu-kovacica.tex: SHA256 c057884c4f4ebc000dcc9ab727ecaf66e3797dba40363883d1e0fd474244c0b8; 26300 B

Pokrycie DK-01 77/77 i tekst ciągły według raportu 2026-12-09-DA-05-08-DK-01-local-acceptance.md. Globalny resolver, sprawdzenie dotkniętych zastosowań, bramka notacji i aktualny odbiór techniczny pozostają osobne. Zapis integracyjny z aktualnym lease; dedykowane CI zostanie żądane osobnym marker-only commitem.
