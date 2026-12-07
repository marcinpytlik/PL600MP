# Exercise 7 — Power Automate

Moduł 9. [Instrukcja oryginalna](../../Instructions/Exercises/Exercise07%5BPL-600%5D_Power_Automate_architecture.md). [Wcześniejsza odpowiedź](../../Exercise07%5BPL-600%5D_Power_Automate_architecture/power_automate_architecture.md).

## Wymagania i kontekst
Cztery scenariusze: approval, allowance, recall 200k+, deductible.

## Cztery decyzje
1. Replacement: rekord wniosku, approval z terminem i eskalacją; sprawdź czy zewnętrzny kontakt może korzystać z mechanizmu akceptacji. Zapis decyzji przed wysłaniem notyfikacji, unikatowy klucz wiadomości.
2. Allowance: synchroniczny plug-in/Custom API jeśli wymagana atomowość, kontrola wersji rekordu i retry konfliktu, ledger z unikatowym RepairId. Flow dla powiadomień. Jeżeli biznes dopuszcza opóźnienie, rozważ kolejkę z serializacją per plan.
3. Recall: staging z BatchId, RecallId, SerialNumber, status/attempt/lease. Upsert po kluczu RecallId+CustomerId (tag klienta) oraz mapowanie łóżek. Obsłuż timeout po zapisie, lease recovery, DLQ, 429/Retry-After, kontrolę liczby wejść/wyjść. Przy 200k użyj wsadowej integracji lub bulk API po sprawdzeniu wsparcia tabel i limitów. Nie zakładaj, że pętla flow jest wystarczająca.
4. Deductible: synchroniczne wyliczenie przy zapisie, opcjonalny podgląd UI; progi wieku z wersją i datą referencyjną. Test granic przed/po rocznicy i odświeżenia formularza.

## Walidacja
Powtórka importu nie tworzy duplikatów; konflikt allowance nie daje ujemnego salda; deductible widoczny po zapisie.

Status: projekt referencyjny, testy tenant nieprzeprowadzone. [Notatki wykładowcy](INSTRUCTOR-NOTES.md).

