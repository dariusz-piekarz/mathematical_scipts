# MMT-26 — audyt kontrolny źródeł

Sprawdzony stan: 0bb3d5ea1153bf6625eb9f19071476d7fd3046b0.
Blob rozdziału: b587e5bc80b123b274c4d7312256da6f3da9fd74.

## Kontrola matematyczna
- Rozróżnienie obliczeniowego poziomu zerowego i formuł ograniczonych: sprawdzono efektywne rozpoznawanie składni, zakończenie ewaluacji i argument diagonalny.
- Domkniętość klas: sprawdzono łączenie bloków, dualność, przeciwobrazy oraz kwantyfikowanie ograniczone przez całkowite funkcje rekurencyjne. W dowodzie indukcyjnym uwzględniono pusty zakres i kodowanie skończonej listy świadków.
- Zgodność definicji syntaktycznych i obliczeniowych: sprawdzono dobór opisu śladu według ostatniego kwantyfikatora oraz użycie całkowitości programu. Rozróżniono prawdę w modelu standardowym od dowodliwości w PA.
- Relacje uniwersalne: sprawdzono konstrukcję dla obu parzystości poziomu, również dla kodów niepoprawnych i programów częściowych. Argument diagonalny daje ścisłość, a kodowanie przekrojów daje zupełność.
- Klasyfikacje H, K, TOT, FIN, INF, EQ: sprawdzono przynależność do klas i kierunki redukcji. W przypadku FIN uwzględniono graniczny przypadek świadka 0 i nieograniczoność kandydatów przy braku świadka.
- Nie wykryto nowych usterek w przeglądzie źródeł.

## Integralność
16 etykiet rozdziału, 34 wystąpienia odsyłaczy (wszystkie mają cele w MMT), brak duplikatów etykiet w jedenastu rozdziałach, brak błędów zagnieżdżenia środowisk MMT-26. Rozdział włączono dokładnie raz po MMT-18. Brak ćwiczeń pozostawionych czytelnikowi do samodzielnego rozwiązania.

Wynik: zero nowych usterek w audycie źródeł. Gotowość do MMT-27. Nie wykonano kompilacji PDF, CI ani formalnej weryfikacji dowodów.
