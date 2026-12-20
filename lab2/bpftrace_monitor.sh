#!/bin/bash
sudo bpftrace -e 'tracepoint:sched:sched_process_fork { @processes = count(); } interval:s:10 { exit(); }'
