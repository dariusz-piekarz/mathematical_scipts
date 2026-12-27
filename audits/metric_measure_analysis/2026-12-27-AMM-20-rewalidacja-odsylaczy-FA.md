# AMM-20 — rewalidacja dwóch odsyłaczy po migracji AF

Stary blob `26135ba242e0e038fc18030922f5c226f9c40c60`, obecny `aaf261f706490b817b7c474dd70c2ea65f2e9315`.
W jedynym zmienionym fragmencie dowodu odsyłacze FA-26 do słabej zwartości kuli i twierdzenia Eberleina--Šmuliana zastąpiono FA-14 (historyczne etykiety `thm:reflexive-ball26`, `thm:eberlein-smulian26`). Cele sprawdzono w rzeczywistym źródle FA-14 i teście `test_ch20_identity_and_references`; hipotezy refleksywności i słabej zwartości nie uległy zmianie. R3/S3 i rewalidacja zmienionej delty; nie ponawiamy całego wcześniejszego audytu. Nowa produkcja AMM oczekuje.
