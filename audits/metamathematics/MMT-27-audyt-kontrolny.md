# MMT-27 — audyt kontrolny źródeł

Sprawdzony stan: ed841baea4340be6c9a9a0f1a45314f036ec6d86.
Blob rozdziału: 709b24235cea6bf4bd9d1b439023ba59e04083d5.

## Kontrola matematyczna
- Problemy prawdziwości logicznej, spełnialności i niespełnialności: sprawdzono dualność negacji, obsługę niepoprawnych kodów i efektywność sprawdzania skończonych dowodów.
- Twierdzenie Churcha: sprawdzono konstrukcję zdania z kodu wejścia, egzystencjalną arytmetyzację śladu, zastosowanie Sigma_1-zupełności Q i kontrmodel standardowy dla wejścia spoza zbioru. Skończoność aksjomatów Q jest istotna dla implikacji. Dowód nie wymaga twierdzeń o niezupełności.
- Zupełność problemów decyzyjnych: sprawdzono kierunki redukcji, przypadek niepoprawnych kodów oraz przynależność do odpowiednich klas hierarchii arytmetycznej. Wniosek dla skończonych przesłanek uwzględnia wszystkie wolne zmienne, pusty zbiór przesłanek i brak wolnych zmiennych.
- Przekład relacyjny: sprawdzono arności symboli wykresów, istnienie i jednoznaczność funkcji, indukcję po termach i formułach, świeżość zmiennych oraz oba kierunki zachowania prawdziwości logicznej. Przykład S(0)=x jest równoważny przekładowi przy aksjomatach wykresów.
- Rozróżnienie pełności, niezupełności i nierozstrzygalności: sprawdzono zakres twierdzeń i przykład zdania mającego wyłącznie modele nieskończone.
- Nie wykryto nowych usterek w przeglądzie źródeł.

## Integralność
10 etykiet rozdziału, 27 wystąpień odsyłaczy (wszystkie mają cele w MMT lub rozdziałach MOD-27 i MOD-28), brak duplikatów etykiet w sprawdzonym zbiorze źródeł, brak błędów zagnieżdżenia środowisk MMT-27. Rozdział włączono dokładnie raz po MMT-26 przed MMT-19. Plik główny deklaruje zewnętrzne odsyłacze do teorii modeli. Brak ćwiczeń pozostawionych czytelnikowi do samodzielnego rozwiązania.

Wynik: zero nowych usterek w audycie źródeł. Gotowość do MMT-28. Nie wykonano kompilacji PDF, CI ani formalnej weryfikacji dowodów; rozwiązywanie odsyłaczy między dokumentami w skompilowanym PDF nie zostało sprawdzone.
