# LeadForge

## Русский

Локальный менеджер B2B-лидов: импорт списка организаций из CSV, устранение дублей, поиск, статусы и экспорт. Не собирает персональные контакты и не отправляет сообщения.

Python 3.11+. Запуск из корня:

```bash
python -m leadforge --db leads.db import examples/companies.csv
python -m leadforge --db leads.db list
python -m leadforge --db leads.db status example.com qualified
python -m leadforge --db leads.db export leads.csv
```

Тесты: `python -m unittest discover -s tests -v`.

## English

Local B2B lead manager: import organization records from CSV, deduplicate domains, search, update pipeline status and export. No personal-contact harvesting or messaging.

Python 3.11+. Run from the repository root:

```bash
python -m leadforge --db leads.db import examples/companies.csv
python -m leadforge --db leads.db list
python -m leadforge --db leads.db status example.com qualified
python -m leadforge --db leads.db export leads.csv
```

Tests: `python -m unittest discover -s tests -v`.

Early portfolio release / Первая версия для портфолио.
