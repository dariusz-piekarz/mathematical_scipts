# OP10 — rozbudowa przykładów i spójność OP09–10, 30.11.2026

Commit źródłowy 8234f0a7a6f42ff966f3e5524400f6ea6fe01059, blob 456ea6db78f2995f70f5a845abab61d52669d71c.

Dodano szczegółowy przykład samosprzężonego operatora diagonalnego Te_n=e_n/n: dobrze określone działanie, norma i samosprzężoność, jawna odwrotność poza zwartym zbiorem K, jednowymiarowe jądra dla 1/k, przybliżone widmo punktowe, widmo ciągłe w zerze, dokładny obraz i indeks Fredholma dla izolowanych wartości własnych oraz ciąg Weyla dla zera. W dowodzie brzegu widma zastąpiono powtórzenie oszacowania rezolwenty odwołaniem do nowego wniosku OP09. Uaktualniono komentarz źródłowy o migracji AF31. Zachowano przykład przesunięcia jednostronnego i jego etykietę migracyjną.

Kontrola statyczna: 469 wierszy, 12 unikalnych etykiet, zbilansowane środowiska; 15 wystąpień ref, brak nierozwiązanych w sprawdzonych OP04/05/09/10 (0). Alias AF31 do OP10: ex:unilateral-shift31 -> ex:op10-unilateral-shift. Nie uruchomiono lokalnej kompilacji, nie odebrano PDF. Czyste stabilizacje nowego bloba 0/2. Kolejny etap: pierwszy przebieg merytoryczny, pełne porównanie przykładu przesunięcia z archiwum AF31 oraz CI.
