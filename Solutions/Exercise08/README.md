# Exercise 8 — Bezpieczeństwo

Moduł 10. [Instrukcja oryginalna](../../Instructions/Exercises/Exercise08%5BPL-600%5D_Security_model.md). [Wcześniejsza odpowiedź](../../Exercise08%5BPL-600%5D_Security_model/security_model_fabrikam.md).

## Wymagania i kontekst
DLP, BU, role, access teams, column security i Power Pages.

## Macierz uprawnień
| Persona | Lead/Opportunity | Rabat | Visit |
|---|---|---|---|
| Small sales | BU read/write wg obowiązków | request/read | dozwolone |
| Large sales | user + udostępnienia Access Team | request/read | dozwolone |
| Manager | BU/team | approve po walidacji | wg obowiązków |
| Reception | brak | brak | check-in, minimum danych |
| Portal visitor | brak | brak | własne requesty |

Role tabel i zakresy rekordów oddziel od Column Security Profiles (Discount: read/update/create wg roli; sprawdź czy kolumny wspierają zabezpieczenie). Lookup Approver nie traktuj jako zabezpieczenia kolumnowego bez sprawdzenia wsparcia. Synchroniczny plug-in sprawdza rzeczywistego aktora, rolę, brak samodzielnej akceptacji i zmianę statusu; nie ufa wartości Approver z klienta. Uprawnienia są addytywne. BU według granic dostępu, nie kopiuj bezrefleksyjnie całego organigramu. Power Pages: Contact scope, Web Role, table permissions, kontrola create/update/cancel i test Web API. DLP: Business/Non-business/Blocked, zakres tenant/environment i wyjątki dla nieblokowalnych konektorów; kontrola makerów i tożsamości połączeń. Licencja nie zastępuje uprawnień.

## Walidacja
Negatywne testy API i UI: brak obcych wizyt, brak samodzielnego rabatu, brak sprzedaży dla recepcji.

Status: projekt referencyjny, testy tenant nieprzeprowadzone. [Notatki wykładowcy](INSTRUCTOR-NOTES.md).

