# campaign-report

Скрипт читає погодинну статистику вихідної кампанії з CSV і виводить:

- години, де `abandon_rate_pct` більше 3;
- години, де `avg_talk_time_sec` відхиляється від медіани більш ніж на 40%.

## Запуск

Потрібен Python 3, додаткові бібліотеки не потрібні.

```bash
git clone https://github.com/dilchyshyn/campaign-report.git
cd campaign-report
python3 campaign_report.py
```

Інший файл можна передати аргументом:

```bash
python3 campaign_report.py шлях/до/файлу.csv
```

Опис колонок: `data/case4_README.txt`.
