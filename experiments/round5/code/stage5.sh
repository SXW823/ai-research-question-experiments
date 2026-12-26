# one foreground segment: run generation up to N seconds, then sync
cd ~/r4; pgrep -f gen5.py >/dev/null || (HF_HUB_OFFLINE=1 setsid nohup ~/venv/bin/python gen5.py ${C:-parts} >> gen5.log 2>&1 &)
e=$((SECONDS+${1:-570})); while [ $SECONDS -lt $e ]; do sleep 10; pgrep -f gen5.py >/dev/null || break; done
cp r5.jsonl ../../round5/raw/ 2>/dev/null; wc -l < r5.jsonl; tail -1 gen5.log
