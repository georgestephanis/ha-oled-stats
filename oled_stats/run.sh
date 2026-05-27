#!/bin/sh

SCRIPT=$(python3 -c "import json; d=json.load(open('/data/options.json')); print(d.get('script','monitor'))")
ROTATION=$(python3 -c "import json; d=json.load(open('/data/options.json')); print(d.get('rotation',1))")

export OLED_ROTATION="${ROTATION}"

echo "Starting OLED stats display: script=${SCRIPT} rotation=${ROTATION}"

cd /app

case "$SCRIPT" in
  monitor)  exec python3 ha_monitor.py ;;
  stats)    exec python3 ha_stats.py ;;
  psutil)   exec python3 ha_psutil.py ;;
  *)        echo "Unknown script: ${SCRIPT}"; exit 1 ;;
esac
