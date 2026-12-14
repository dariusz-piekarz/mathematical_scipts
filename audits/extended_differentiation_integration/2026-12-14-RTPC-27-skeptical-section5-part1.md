# RTPC-27 — sceptyczny odbiór sekcji 5, partia 1 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14; podstawa ITER6 97a0ddf209cb2f8def5424f8191a1d75ef7e7400; źródło 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77, wiersze 1694–2016. Raport zakresu 456a2416bb14882b3ceaf31b67552544abd76bdf; naprawa 53f2f928de7924d1e9d241338dc12fb6ddec08ef, pierwsza stabilizacja 3f356e8d886d09ebe7a32ecde37d8a9e23cac965, druga stabilizacja 1aec23a5184fc31c779077fc601e6783858576d1; poprzedni punkt wznowienia 04686e7a9b5a72b7c829f4b51663d0203752b69d. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, bloby standardów i planu zgodne z poprzednim odczytem. Aktualny blob identyczny z drugą stabilizacją.

| Jednostka | R3 | S3 | Sceptyczny odbiór |
|---|---|---|---|
| def:uniform-integrability15b | PASS | PASS | PASS (2+1) |
| lem:scalar-vitali15b | PASS | PASS | PASS (2+1) |
| thm:weak-vitali15b | PASS | PASS | PASS (2+1) |
| thm:uniform-vitali15b | PASS | PASS | PASS (2+1) |

Definicja: niepusta rodzina klas L1, mierzalni reprezentanci i niezależność całek od ich wyboru. Dwa warunki UI — ograniczoność norm i jednostajna małość na zbiorach małej miary — są jawne. Przypadek miary zerowej nie powoduje pustych supremów. Nie wymaga się zupełności miary.

Lemat skalarny: zgodność kryteriów ME-08 dzięki skończoności miary i zmianie progu między ostrym a nieostrym ograniczeniem. Dla C przejście do części rzeczywistej i urojonej zachowuje oba warunki UI i zbieżność według miary; całkowalność granicy i zbieżność L1 wynikają z obu rzeczywistych zastosowań oraz nierówności trójkąta. Ograniczenie całki modułu granicy po każdym A nie wymaga punktowej zbieżności całego ciągu ani zamiany supremum z całką: wynika z oszacowania różnicy całek modułów przez normę L1 różnicy.

Vitali dla poszczególnych skalaryzacji: mierzalność granic jest założona, a całkowalność uzyskiwana osobno dla każdego ustalonego testu. Twierdzenia o istnieniu całek zapewniają reprezentację; oszacowanie supremum po A nie jest mylone z supremum po kuli jednostkowej. Całkowalność Pettisa granicy w tym wariancie jest osobną hipotezą, a w przypadku refleksywnym wynika z surjektywności J_X dla całek po wszystkich A. Wersja Gelfanda używa ewaluacji na Y, nie na Y''. Topologie słaba i słaba z gwiazdką właściwe dla przestrzeni wartości całek.

Jednostajny Vitali: M(A) i M_h(A) kontrolują wszystkie wyrazy i graniczne skalaryzacje przez lemat; skalowanie poza kulę obejmuje wszystkie testy, w tym zerowy. Wspólny wybór progu eta i małej miary delta wykorzystuje skończoność miary, a wspólny indeks dla całej kuli wynika z założenia z supremum. Zbiory przekroczenia zależą od testu, lecz oszacowanie 2M+eta*mu(S) jest jednostajne. Nie potrzeba mierzalności supremum po nieprzeliczalnej rodzinie funkcjonałów ani zamiany supremum z całką. Zbieżność półnorm daje normową zbieżność całek jednostajnie po A. Domkniętość obrazu izometrii J_X dzięki zupełności X zapewnia reprezentowalność granicy dla każdego A, bez refleksywności. Warunek zbieżności norm według miary jest tylko wystarczający i wymaga mierzalności norm; inkluzje zbiorów przekroczenia są poprawne w obu wariantach.

Zależności zgodne z obiema stabilizacjami: ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b, RTPC-22 0fd7a8e40ecd2149f495e405b1580a33b9b29aff, RTPC-24 46d373f8d6d110f224173456cf8a666173ca177d, RTPC-25 88cbd3ebd86ad248036ba46e53c5c93a6ec53868, RTPC-26 e1ffa1d80de8b2ad35a55ed10821a7b672377bc7. 10/10 różnych celów odsyłaczy rozpoznano źródłowo przez bieżący tekst i zgodność z poprzednimi odczytami (trzy cele lokalne). Cztery etykiety, trzy dowody, stos środowisk zbilansowany.

Rejestry i inwentaryzacja zgodne z poprzednim punktem: audit_registry e95a92bdde4f8d0cd52973f4f08c889e7a209137, global_library_inventory 1deb72582abc1ec39260ceee144f60eae62b734b, example_detail_audit fd0aa5adc4a5b2b33d6e98fb0c02ff5e29854283, global_detail_audit d59356875d946e62d0a42fc1ef1e808ad268d114. Bez nowych defektów, zmian źródła, rejestrów, wykonawczego resolvera i CI/PDF. Formalne E3/DG-01 otwarte.

Sekcja 5 partia 1: 4/4 jednostki, 3/3 dowody; sekcja 5 ogółem 4/8 jednostek, 3/5 dowodów, 0/2 przykładów. Sceptyczny odbiór RTPC-27: 25/60 jednostek, 22/49 teorii w dotychczasowej klasyfikacji, 17/39 dowodów, 3/11 formalnych przykładów.

**RTPC-27 — Następnie:** sceptyczny odbiór sekcji 5, partia 2 — kryterium zbieżności w półnormie, Vitali dla całki Bochnera oraz dwa przykłady rozróżniające warunki zbieżności. Cztery jednostki, dwa dowody, dwa przykłady. Bez ponawiania sekcji 1–4, partii 1 sekcji 5 i historycznych rachunków.
