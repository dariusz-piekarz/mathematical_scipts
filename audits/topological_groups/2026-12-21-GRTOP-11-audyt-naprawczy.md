# GRTOP-11 — audyt naprawczy, 21.12.2026

Źródło: `drafts/pl/topological_groups/11-reprezentacje-grup-zwartych.tex`, blob `fbcf9935db14075baeb6436c83291d731f743cb5`, commit `8db4c0de5f48ad68d007a02bac657397d06958fb`.
Plan: `bf7e813fb95b76a0bd0b10e21f9d33b1bda0f6c7`; AGENTS: `b647f146624ff4ee1249735e27ee5bee174649d7`.

## Właściciele i zakres

Na ITER6 `cd55787f1c2c73c91b8135a7aaaf4a2d67949356` sprawdzono 60 rozdziałów i szkiców w katalogach HA, TR i AA, wraz z wyszukiwaniem nazw i możliwych bezimiennych postaci współczynnikowych. TR-01 (Maschke) i TR-02 (Schur, ortogonalność współczynników i reprezentacja regularna) obejmują grupy skończone. Lemat Schura ma dowód czysto algebraiczny; w GRTOP-11 jego krótkie przypomnienie służy samodzielności wywodu, a właściwym nowym krokiem jest uśrednianie całką. HA-25 dowodzi dualności Pontriagina i twierdzenia Plancherela dla grup lokalnie zwartych abelowych; nie zawiera ogólnego Petera–Weyla. W AA nie znaleziono odpowiednika. W globalnym planie GLR jest wpis planistyczny, nie dowód. Pełny dowód współczynnikowy dla zwartych grup Hausdorffa pozostaje w GRTOP-11. Nie jest to twierdzenie o rozkładzie dowolnej silnie ciągłej reprezentacji Hilbertowskiej.

## Przegląd jednostek

- Definicje i uśrednianie: prawostronna niezmienniczość wynika z jednoznaczności miary po prawym przesunięciu; całka zachowuje dodatnią określoność, a niezmienniczość dopełnienia wynika z unitarności. Rozkład obejmuje przestrzeń zerową. Ciągłość ograniczeń wynika z ograniczenia operatorów na niezmienniczą podprzestrzeń; dopowiedzieć.
- Schur i ortogonalność: jądro i obraz są niezmiennicze; istnienie zespolonej wartości własnej daje wersję skalarną. Uśrednienie odwzorowania używa lewej niezmienniczości; ślad, sprzężenie i kolejność indeksów dają `delta_{ki} delta_{ell j}/d_rho`. Połączyć z TR-02 zamiast przenosić wyniki dla charakterów grup skończonych.
- O(2): zwarte w przestrzeni macierzy, a dwie osie własne zespolone obrotu zamienia odbicie, więc reprezentacja jest nieprzywiedlna. Nie potrzeba dodatkowego przykładu.
- Rozdzielanie punktów: lemat o odcięciu GRTOP-07 stosuje się do jedynki i otwartego dopełnienia dwóch punktów. Symetria jądra daje samosprzężoność, podstawienie z=gw przy lewej mierze daje równoważność, a h(e_G)=-1 i dodatnia miara otoczeń gwarantują L_aT≠T. Przestrzeń własna niezerowej wartości własnej jest skończenie wymiarowa; nie używa się przemienności ani jednoczesnej diagonalizacji. Ciągłość reprezentacji działa także bez metryzowalności.
- Peter–Weyl: iloczyn współczynników pochodzi z reprezentacji tensorowej, sprzężenie z reprezentacji sprzężonej. Algebra jest samosprzężona i rozdziela punkty; zupełność w L² wynika z gęstości w C(G) i regularności skończonej miary. Wniosek topologiczny korzysta z iniekcji ze zwartej przestrzeni do przestrzeni Hausdorffa i nie wymaga metryzowalności ani przeliczalności reprezentacji.

## Do poprawy przed E3/DG-01

1. **Granularność dowodu splotowego.** Pokazać oszacowanie normy operatorowej różnicy jąder przez ich odległość jednostajną przy `mu(G)=1`; jawnie nazwać wydzielone przybliżenia operatorami skończonego rzędu. Przy przesunięciach podać argument skończonego podpokrycia dla ciągłości w normie supremum, zamiast polegać na intuicji metrycznej. Wskazać bezpośrednio spektralny odsyłacz OP-14.
2. **Samodzielność i odsyłacze.** W gęstości w L² wskazać regularyzację z GRTOP-07 (skończona na G, więc sigma-skończona, stąd wewnętrzna regularność także na zbiorach borelowskich na mocy ME-20) i użyć jawnie lematu o odcięciu. Do zespolonego Stone’a–Weierstrassa dodać AM2-12, a przy lemacie Schura odsyłacz porównawczy TR-02.
3. **Typy i pierwsze użycia.** Przenieść konwencję iloczynu skalarnego przed definicję unitarności, zapisać hipotezę jako `rho:G→GL(V)` w twierdzeniu o redukowalności, dopowiedzieć ciągłość ograniczenia do W i wskazać zbiór, z którego wybiera się przedstawicieli (macierze w U(n), n≥1). Zapisać wprost całkę z `sigma_{kℓ} overline(rho_{ij})` z dziedziną i miarą; w przykładzie uściślić `M_2(R)` i `I_2`.

Zależności: Haar GRTOP-07 `fc8b306d0c970d7c572534cb7703c98de491eb0a`; rozdzielanie abelowe GRTOP-10 `c563307546a80c8da4c70f8b2af9d8892fda526b`; TR-01 `031002259955bbe840587aacf0f72c8e103183a7`; TR-02 `5b9d126cab593842c802073f5c3b501912bbc695`; AM2-12 `4c045857c6b12f5ae86d896cf9a75e273532003b`, `ma2:thm:approx-stone-complex`; ME-20 `2651209fda382bea9c6ccd40db82af82b533a713`, `lem:radon-sigmafinite-inner-20`; OP-14 `74d3701503c238394121572c240ce714b62f8dad`, `thm:op14-compact-normal`.

Wniosek: nie stwierdzono fałszywej tezy ani kroku wymagającego nowych hipotez. Trzy grupy redakcyjno-dowodowych doprecyzowań pozostają do naniesienia. Audyt nie nadaje statusów formalnych E3/DG-01 ani S3/R3; nie kompilowano i nie scalano.
