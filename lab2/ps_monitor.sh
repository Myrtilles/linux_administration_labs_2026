#!/bin/bash
DURATION=10
END=$((SECONDS+DURATION))
TMP=$(mktemp)
while [ $SECONDS -lt $END ]; do ps -eo pid=,comm= | awk '$2 !~ /^\[.*\]$/ {print $1}' >> "$TMP"; done
echo "ps count: $(sort -u "$TMP" | wc -l)"
rm -f "$TMP"
