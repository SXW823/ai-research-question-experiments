# one foreground segment: run generation up to N seconds, then sync
cd ~/r4; pgrep -f gen4.py >/dev/null || (HF_HUB_OFFLINE=1 setsid nohup ~/venv/bin/python gen4.py source,map,shuffled,selfmap >> gen.log 2>&1 &)
e=$((SECONDS+${1:-570})); while [ $SECONDS -lt $e ]; do sleep 10; pgrep -f gen4.py >/dev/null || break; done
cp r4.jsonl ../../round4/raw/ 2>/dev/null; wc -l < r4.jsonl; tail -1 gen.log
