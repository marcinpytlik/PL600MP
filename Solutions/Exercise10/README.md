# Exercise 10 — Dynamics 365

Moduł 12. [Instrukcja oryginalna](../../Instructions/Exercises/Exercise10%5BPL-600%5D_D365_architecture.md). [Wcześniejsza odpowiedź](../../Exercise10%5BPL-600%5D_D365_architecture/evaluate_requirements_first_party_apps.md).

## Wymagania i kontekst
Fit-gap Sales, Customer Service, Field Service: konfiguracja, rozszerzenie, integracja i NFR.

## Macierz 20 wymagań
| ID | Decyzja | Weryfikacja |
|---|---|---|
| Sales 1 | Quick View Account | Kontakt pokazuje parent account |
| Sales 2 | Price list + reguła daty i umowy | Po wygaśnięciu standardowa cena, bez zmian historycznych |
| Sales 3 | Zachowaj WPF lub oceń CPQ; katalog nie jest pełnym CPQ | Konfiguracja przypisana do Opportunity |
| Sales 4 | Form designer/JS; doprecyzuj oczekiwanie | Formularz zgodny z rolą, bez mylenia z widokiem |
| Sales 5 | Subgrid/virtual table/PCF zależnie od źródła | Aktualność wg uzgodnionego SLA |
| Sales 6 | Assign owner team + notyfikacja; uwzględnij walutę | Próg >1 mln USD, jedna notyfikacja |
| Sales 7 | BPF instance jako źródło; projekcja etapu do Lead jeśli potrzebna | Zmiana etapu aktualizuje grid |
| CS 1 | Entitlement + proces zakupu z Case | Zakup i aktywacja bez opuszczenia kontekstu |
| CS 2 | Flow na wyczerpanie entitlement | Jedna oferta na zdarzenie |
| CS 3 | Conditional Access + test klientów mobilnych i przeglądarek | Dostęp z mobile zablokowany |
| CS 4 | Work Order + resource scheduling | Wykwalifikowany dostępny technik |
| CS 5 | Odtwórz/importuj chart jako systemowy z widokiem current user | Każdy widzi własne sprawy bieżącego tygodnia |
| CS 6 | BPF instance/projekcja aktywnego etapu | Grid pokazuje aktualny etap |
| CS 7 | Doprecyzuj zależność między formami; JS dla sekcji | Przypadki UI zgodne z wymaganiem |
| FS 1 | LMS integration + Resource Characteristics | Powtórne zdarzenie nie dubluje skill |
| FS 2 | NFR pomiar 5,25 s, urządzenie i scenariusz | Raport p95 oraz maksimum względem wymogu |
| FS 3 | Serwerowa walidacja certyfikacji i supervisor approval | API odrzuca niedozwolone zamknięcie |
| FS 4 | Standard Work Order Type + walidacja serwerowa | Brak typu odrzucony również przez API |
| FS 5 | Schedule Board; self-booking potwierdź w tenant lub rozszerz | Technik nie rezerwuje dla innych |
| FS 6 | Remote triage, KB, telemetry opcjonalnie | Zmierz zbędne wyjazdy i ryzyko false negative |
BPF: nie opieraj projektu na przestarzałych polach ProcessId/StageId rekordu głównego. Nie zakładaj automatycznej konwersji personal chart ani dostępności self-booking bez demonstracji.

## Walidacja
Każde z 20 wymagań ma kategorię, decyzję i test; funkcje zależne od licencji potwierdzone w tenant.

Status: projekt referencyjny, testy tenant nieprzeprowadzone. [Notatki wykładowcy](INSTRUCTOR-NOTES.md).

