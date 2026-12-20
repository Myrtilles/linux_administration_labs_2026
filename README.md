# linux_administration_labs_2026
## Лабораторная работа №1: Резервное копирование на FTP-сервер
* `lab1/backup.sh` — скрипт поиска активного FTP-сервера по маске сети, упаковки целевой директории без родительского пути и отправки архива.
* `lab1/simple_ftp.py` — тестовый FTP-сервер на Python.
* `lab1/mybackup.service` и `lab1/mybackup.timer` — юниты `systemd` для ежечасного запуска.
* Задача `crontab`: `0 * * * * /usr/local/bin/backup.sh /etc/ssh 127.0.0.0/29 >> /var/log/backup.log 2>&1`

## Лабораторная работа №2: Мониторинг процессов (`ps` vs `eBPF` / `bpftrace`)
* `lab2/ps_monitor.sh` — polling-опрос процессов через `ps` за 10 секунд с фильтрацией потоков ядра (`[...]`).
* Команда `bpftrace`: `sudo bpftrace -e 'tracepoint:sched:sched_process_fork { @processes = count(); } interval:s:10 { exit(); }'`
* **Результаты замеров за 10 секунд:** `ps` зафиксировал **869** уникальных процессов, `bpftrace` — **2901** процесс (потери `ps` составили **70%**).

## Лабораторная работа №3: Экспорт счетчиков eBPF в Prometheus и Grafana
* `lab3/ebpf_exporter.py` — экспортер счетчиков ядра (`sched_process_fork`, `sys_enter_execve`) с хоста в формат Prometheus (порт `9435`).
* `lab3/prometheus.yml` и `lab3/docker-compose.yml` — инфраструктура сбора и визуализации метрик в Docker.
