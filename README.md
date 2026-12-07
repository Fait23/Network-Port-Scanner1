# Network-Port-Scanner

Многопоточный TCP-сканер базовых сетевых портов на Python для первичной разведки и аудита доступности сервисов.

## Возможности и стек
* **Язык:** Python 3 (`socket`, `concurrent.futures.ThreadPoolExecutor`)
* **Функциональность:** проверка популярных портов (SSH, HTTP/HTTPS, SMB, RDP, PostgreSQL, MySQL и др.) с определением имени службы.

## Запуск
```bash
python scanner.py
