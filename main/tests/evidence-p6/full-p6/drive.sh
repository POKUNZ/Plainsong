#!/bin/bash
cd /home/claude/p6; R=/home/claude/p6-run6; M=/home/claude/p6-mut6
date > $R/STARTED
python3 -m http.server 8765 --bind 127.0.0.1 > $R/server.log 2>&1 &
SP=$!; sleep 1
PS_URL=http://localhost:8765/index.html node tests/phase6.test.js tests/fixtures-wav $R/wfull9 $R/full9.json > $R/full9.log 2>&1; echo "exit $?" >> $R/full9.log
kill $SP
python3 -I tests/test_mutant_verdict_6.py > $R/runner-controls.log 2>&1; echo "exit $?" >> $R/runner-controls.log
date > $M/STARTED
tests/run_mutants_6.sh /home/claude/p6 $M/ev $M/work > $M/run.log 2>&1; echo "exit $?" >> $M/run.log; date >> $M/run.log
echo done > $R/DONE
