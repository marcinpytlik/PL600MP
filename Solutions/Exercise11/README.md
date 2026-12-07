# Exercise 11 — Power Virtual Agents / Copilot Studio

Moduł 13. [Instrukcja oryginalna](../../Instructions/Exercises/Exercise11%5BPL-600%5D_PVA_architecture.md). [Wcześniejsza odpowiedź](../../Exercise11%5BPL-600%5D_PVA_architecture/evaluate_chatbots.md).

## Wymagania i kontekst
Dwa agenty: wewnętrzny pricing i zewnętrzny customer service.

## Dwie architektury agentów
Wewnętrzny agent w Teams z uwierzytelnieniem Entra ID. Odczyt katalogu i reguł cenowych przez autoryzowaną akcję, deterministyczne obliczenie ceny po kraju, walucie i dacie; brak danych oznacza brak odpowiedzi, nie zgadywanie. Zewnętrzny agent: publiczne, zatwierdzone FAQ oddziel od prywatnych dokumentów; logowanie klienta i kontrola Contact–Case po stronie backendu, filtrowanie notatek wyłącznie publicznych. Handoff do konsultanta z kontekstem, transkryptem, zgodą i odpowiednią konfiguracją kanału/licencji. Zachowaj istniejący portal, jeśli spełnia wymagania; Power Pages jest alternatywą, nie obowiązkiem.

```mermaid
flowchart LR
 Seller[Authenticated sales] --> Internal[Internal agent]
 Internal --> Pricing[Authorized pricing action]
 Customer[Customer] --> External[External agent]
 External --> FAQ[Public FAQ]
 External --> Cases[Authorized case API]
 External --> Human[Human handoff]
```
Testy: prompt injection nie ujawnia danych, cudzy Case odrzucony, brak ceny nie generuje wartości, awaria handoff daje bezpieczny kanał kontaktu.

## Walidacja
Cena z autorytatywnego źródła, odmowa dostępu do obcego Case, handoff z transkryptem po zgodzie.

Status: projekt referencyjny, testy tenant nieprzeprowadzone. [Notatki wykładowcy](INSTRUCTOR-NOTES.md).

