# GMT — korekta techniczna kotwicy strony tytułowej

Podczas odbioru korekty funkcji testowych artefakt 17939876170 (dokładne źródło cb2c07c0ef5abaf639e4433b03b5846aecf84564) ujawnił powtórzenie kotwicy page.i w logu pdfTeX. Ten sam błąd występował w poprzednim artefakcie również przed korektą terminologii. Żadnych zmian w rozdziałach, formułach ani dodatkach: w pliku głównym wyłączono kotwice na stronie tytułowej, dodano jednoznaczne zakończenie tej strony i ponownie włączono kotwice przed spisem treści, tak jak w GMET. Dodano regresję dla kolejności tych poleceń.

Lokalny skład po naprawie: 298 stron, 1315 linków, 192 zakładki, 405 celów indeksu, preflight 0; log bez powtórzonych kotwic, niezdefiniowanych odsyłaczy i przepełnień. 376/376 ME/GMT PASS. Produkcję należy potwierdzić na nowym źródle. Rozdziały i dodatki są identyczne bitowo z korektą funkcji/form/pól testowych.
