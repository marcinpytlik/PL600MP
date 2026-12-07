# ADR-003 — rozwiązania i ALM
Status: proposed. Core + moduły funkcjonalne, DEV unmanaged i TEST/PROD managed. Alternatywa: jedna solution (prostsza dla małego MVP, mniej niezależnych wdrożeń). Zależności i shared components wymagają wersjonowania, connection references, environment variables oraz testu importu i odtworzenia. Nie deklaruj możliwości downgrade managed solution bez sprawdzenia.
