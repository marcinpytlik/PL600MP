# Exercise 4 — Model danych

Moduł 5. [Instrukcja oryginalna](../../Instructions/Exercises/Exercise04%5BPL-600%5D_Model_Data.md). [Wcześniejsza odpowiedź](../../Exercise04%5BPL-600%5D_Model_Data/fabrikam_model_data.md).

## Wymagania i kontekst
Wizyta, uczestnicy, zgody, zdjęcia, tracking i sprzedaż.

## Model docelowy
Contact (osoba) i VisitParticipant (udział w wizycie) są odrębne. Visit ma rezerwację, typ i opcjonalne Opportunity. Każdy uczestnik ma zdjęcie, podpis, wersję waiver i czas akceptacji. Gość bez Contact może pozostać uczestnikiem z minimalnymi danymi. Główny uczestnik jest jednoznaczny i tylko on ma przypisanie urządzenia. Walidacja check-in wymaga kompletności danych wszystkich uczestników. Retencję zdjęć i podpisów uzgodnić z właścicielem danych.

```mermaid
erDiagram
 CONTACT o|--o{ VISIT_PARTICIPANT : identifies
 VISIT ||--|{ VISIT_PARTICIPANT : contains
 OPPORTUNITY o|--o{ VISIT : relates
 VISIT_PARTICIPANT ||--o{ PHOTO : has
 VISIT_PARTICIPANT ||--o{ WAIVER_ACCEPTANCE : signs
 VISIT_PARTICIPANT ||--o{ DEVICE_ASSIGNMENT : receives
 TRACKING_DEVICE ||--o{ DEVICE_ASSIGNMENT : used
 DEVICE_ASSIGNMENT ||--o{ TRACKING_EVENT : produces
```

Tracking: subgrid przypisań i zdarzeń na właściwym poziomie relacji albo agregat/PCF. Virtual table tylko po sprawdzeniu providera i relacji. Marketing: osobno liczba wizyt, liczba unikatowych Opportunities i wygrane po wizycie w ustalonym oknie; unikaj wielokrotnego liczenia jednej szansy.

## Walidacja
Każdy uczestnik ma własne zdjęcie i zgodę; tylko główny ma urządzenie; wizyty turystyczne bez Opportunity.

Status: projekt referencyjny, testy tenant nieprzeprowadzone. [Notatki wykładowcy](INSTRUCTOR-NOTES.md).

