# HA-19 — audyt 03: Holmstedt, identyfikacja Lorentza, Marcinkiewicz

Źródło robocze po poprawkach: blob f0bceae64740ab523ff71b96614a08541c6fc8ed, commit 61e2040a496cda11db8380f700065c09e4367566.

Sprawdzono końcową część rozdziału: siedem etykiet (dwie dla Holmstedta, dwie dla identyfikacji, dokładny K dla L1/Linf, wniosek Lorentza, ogólny Marcinkiewicz). Poprawiono pisownię nazwiska Holmstedt, jawnie podano dziedzinę K i sigma-skończoność. Rozpisano oszacowania P i Q z Höldera i Minkowskiego, całkę potęgową, obcięcie modułu i identyfikację przestawień z użyciem wymiernych poziomów. Uzasadniono przynależność do sumy także przy p1=infty na podstawie skończoności wyrażenia po prawej. W identyfikacji Lorentza rozpisano zmianę zmiennej, równoważność norm sumy nieujemnych składników, przypadek q<p_i przez potęgowe oszacowanie splotu i zamianę kolejności sum, oraz oba kierunki inkluzji. W twierdzeniu Marcinkiewicza doprecyzowano dziedzinę, wykładniki pośrednie, oszacowania przestawień z definicji słabego typu także dla r_i=infty oraz dokładny czynnik A0^(1-theta) A1^theta.

Wszystkie 29 etykiet zachowano w tej samej kolejności, 1334 wiersze, zrównoważone środowiska. Pierwszy audyt merytoryczny całego kandydata HA19 zakończony z poprawkami. Nie jest to czysta stabilizacja ani audyt kontrolny. Nadal potrzebne: audyt skróconego HA10, kontrola relokacji i aliasów globalnych, dostosowanie walidatora, kompilacja pełnego kandydata HA10/HA19, PDF, stabilizacja i audyt kontrolny. Nie aktywowano.

HA17: ponowny CI książek 46283745142 po poprawce prefiksu PDE zakończony success. CI aplikacji 46283745231 nie zwrócił jeszcze jobów podczas kontroli; wynik pozostaje niepotwierdzony.
