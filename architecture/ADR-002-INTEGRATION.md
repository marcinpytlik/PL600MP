# ADR-002 — niezawodne integracje
Status: proposed. Decyzja: klucze alternatywne, idempotency key, staging/outbox, retry z backoff, dead-letter, correlation ID, retencja. Alternatywa: bezpośrednia pętla flow bez checkpointu (odrzucona dla masowych importów). Koszt: tabele i operacje utrzymaniowe. Weryfikacja: timeout po commit, powtórzenie snapshotu, 429, częściowa awaria i wygaśnięcie cache.
