# AL-17 — druga stabilizacja twierdzenia Perrona

Data: 2026-12-07. Blob 9a4e07619eda64faff518ce4a0813e0aefd56146. Drugi odczyt po stabilizacji 01. TeX bez zmian.

## 17.8 — PASS

Kontrola kwantyfikatorów: n>=1, A rzeczywista, u ściśle dodatni, para własna nad C. Stożek zawiera zero, ale równoważność ścisłej dodatniości słusznie wyklucza x=0. Test na e_j obejmuje wszystkie kolumny. Dla dowolnego z!=0 zachodzi |Az|<=A|z|<=cAu współrzędnie, c=max |z_j|/u_j>0. W indeksie osiągającym maksimum dzielnik cu_i jest dodatni; nie jest potrzebna odwracalność A ani dodatniość jej sum wierszy. Istnienie co najmniej jednej wartości własnej nad C zapewnia wielomian charakterystyczny stopnia n. Oszacowanie obowiązuje także przy rho=0. Rozróżnienie porządku współrzędnego i porządku Löwnera jest zachowane.

## 17.9 — PASS

- Istnienie: dla x>0 o sumie 1, (Ax)_i>=m>0. Podpoziomica f<=M jest dokładnie przecięciem zwartego sympleksu obciętego x_i>=m/M z warunkiem ciągłym f<=M. Nie zakłada się zwartości otwartej części sympleksu. M jest skończone i dodatnie. Minimum na podpoziomicy jest globalne; funkcja jednorodna stopnia zero na dodatnim stożku. Gdy d=ru-Au jest niezerowy nieujemny, (Ad)_i>0 dla każdego i, zatem f(Au/sum(Au))<r. Wniosek Au=ru, a oszacowanie 17.8 identyfikuje r z rho(A).
- Dominacja: sprawdzono niezależnie metodą średnic. Dla C=r^{-1}D^{-1}AD, D=diag(u), sumy wierszy wynoszą 1. Niech delta=min c_ij>0. Jeśli n delta=1, C ma wszystkie elementy 1/n i działa zerowo na ilorazie przez wektory stałe. W przeciwnym razie C=delta J+(1-n delta)Q, gdzie J ma wszystkie elementy 1, a Q jest nieujemna o sumach wierszy 1. Dla zespolonego z i osc(z)=max_ij |z_i-z_j|, osc(Qz)<=osc(z): różnica dwóch średnich jest sumą ważoną różnic z_k-z_l z wagami q_ik q_jl. Stąd osc(Cz)<osc(z) dla osc(z)>0. Wektor własny z z |mu|=1 musi być stały, więc mu=1. Kontrola potwierdza wniosek źródłowy bez założeń o rzeczywistości widma lub normalności.
- Prostota algebraiczna: niezależny test potencjalnego łańcucha uogólnionego. Jeżeli (A-rI)w=alpha u, alpha!=0, to po pomnożeniu przez v^T otrzymujemy 0=alpha v^T u, sprzeczność. Jest to równoważne wykluczeniu przecięcia obrazu A-rI z jego jednowymiarowym jądrem. W źródle zastosowano poprawny rozkład na Cu i ker(v^T), niewymagający późniejszej postaci Jordana. Dla n=1 argument źródłowy również działa.
- Wektor lewy: zastosowano udowodnione istnienie do A^T; identyczność wielomianów charakterystycznych wynika z niezmienniczości wyznacznika przy transpozycji. Wagi v_i x_i/(v^T x) są dodatnie i mają sumę 1. Zapis średniej ważonej poprawny, bez odwracania znaku nierówności. Dodatni wektor własny dla dowolnej wartości własnej ma wartość r dzięki v^T x>0.

## Zależności i techniczne

Sprawdzono strukturę wcześniejszych rozdziałów o sumach prostych, odwzorowaniach liniowych, wyznacznikach, widmie i porządku Löwnera:
chapters/pl/linear_algebra/02-wymiar-sumy-proste-i-przestrzenie-ilorazowe.tex: 1c73ece0e8677c04b029b49effb15c2ee9608454
chapters/pl/linear_algebra/03-odwzorowania-liniowe-jadro-i-obraz.tex: 640ffe69fe40434bd0fac40e3cd0bf5200ca20ac
chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex: c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508
chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex: bee81195df7b4f31eac0b4a1c75628bf0e68d3d7
chapters/pl/linear_algebra/16-macierze-dodatnie-i-rachunek-blokowy.tex: 77860af906f2b48f5d744d6cc52e762af83f8611

29 etykiet rozdziału unikalnych lokalnie, 2 wystąpienia nowych odsyłaczy rozwiązywalne. Nie zmieniano źródła ani manifestu. CI AL/TS 47861460138 PASS na tym blobie. Nie powtarzano rachunków przykładów z czystego odczytu. Druga stabilizacja: 2/2 sekcje, 2/2 dowody PASS; sceptyczny odbiór teorii i przykładu, pełny resolver, PDF i formalne E3/DG-01 nadal otwarte.
