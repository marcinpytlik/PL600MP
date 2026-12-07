# Exercise 2 — Projekt koncepcyjny

Moduł 2. [Instrukcja oryginalna](../../Instructions/Exercises/Exercise02%5BPL-600%5D_Conceptualize_Design.md). [Wcześniejsza odpowiedź](../../Exercise02%5BPL-600%5D_Conceptualize_Design/pl600_solution.md).

## Wymagania i kontekst
Contoso: 2500 użytkowników, 1,5 mln klientów, trzy regiony; zaprojektuj kanały, routing, serwis i telemetrię.

## Projekt referencyjny
Customer Service odpowiada za Case, SLA, routing i knowledge. Field Service za Work Order i harmonogram. Power Pages i agent obsługują klientów z autoryzacją rekordową. Nocny feed trafia do stagingu, walidacji i upsertu; surowa telemetria pozostaje poza Dataverse, jeśli wolumen tego wymaga. Power BI konsumuje agregaty; opóźnienie raportu trzeba uzgodnić.

| Req | Fit/GAP; priorytet/nakład (szacunek) | Odbiór |
|---|---|---|
| 1 | Config; H/M | Routing zgodny z poziomem wsparcia i typem incydentu |
| 2 | Config; H/S | Agent widzi wyłącznie kwalifikujące się sprawy |
| 3 | Integration; H/M | Chat tworzy Case bez duplikatu |
| 4 | Config; H/S | Agent wyszukuje i wysyła KB |
| 5 | Integration; H/L | Feed nocny ponowiony bez duplikatów |
| 6 | Config; H/M | Technik przypisany wg kompetencji i dostępności |
| 7 | Custom/Integration; H/L | Próg zużycia tworzy listę do kontaktu |
| 8 | Config; H/M | Technik widzi następną wizytę i dojazd |
| 9 | Config/Custom; M/M | Zakup umowy aktualizuje uprawnienia po potwierdzeniu |
| 10 | Config; M/S | Jedna wiadomość po zamknięciu |
| 11 | Config; H/S | Manager widzi naruszenia SLA |
| 12 | Config; H/M | Klient widzi własne sprawy |
| 13 | Integration; M/M | Alert sentymentu trafia do managera |
| 14 | Config; H/S | Timer uwzględnia kalendarz SLA |
| 15 | Config; H/S | Daty i czas otwarcia zgodne z historią |
| 16 | Custom; M/L | Transfer po weryfikacji własności, atomowo i z audytem |
| 17 | NFR; H/L | Uzgodnione p95 w US/UK/India i 1024x768 |
| 18 | Reporting; H/M | Uzgodnione opóźnienie i poprawność KPI |

```mermaid
flowchart LR
 Portal[Power Pages] --> CS[Customer Service]
 Agent[Copilot Studio] --> CS
 CS --> FS[Field Service]
 CS --> DV[Dataverse]
 FS --> DV
 Feed[Manufacturer feed] --> Stage[Validate and upsert]
 Stage --> DV
 Stage --> Telemetry[Telemetry analytics]
 Telemetry --> DV
 DV --> BI[Power BI]
```
Priorytety i effort są przykładowe, nie estymacją kontraktową.

## Walidacja
Wszystkie 18 wymagań mają decyzję, kryterium odbioru i właściciela pytania.

Status: projekt referencyjny, testy tenant nieprzeprowadzone. [Notatki wykładowcy](INSTRUCTOR-NOTES.md).

