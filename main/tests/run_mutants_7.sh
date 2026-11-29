#!/bin/bash
# usage: tests/run_mutants_7.sh <project-dir> <evidence-dir> <work-root>     (one mutant at a time, in the FOREGROUND; own port 8794; deletes only its own work dirs)
# 1. the classifier's own negative controls must pass (tests/test_mutant_verdict_7.py), 2. for every scenario the UNMUTATED app is run once and must pass completely and every needle must match a PASSING
# check, 3. every mutant is run and classified by tests/mutant_verdict_7.py from the FULL, validated results JSON: DETECTED / SURVIVED / SURVIVED-OTHER / ERROR. A mutant whose run timed out, crashed, was
# killed, or left no valid complete JSON is ERROR, never a detection, even if its partial log shows the intended FAIL.
# A mutant is DETECTED only if EVERY assertion in its must_fail (each resolved to one exact check name in the unmutated control) failed on it and its must_pass checks still passed (see mutant_verdict_7.py).
# If any control is invalid the runner ABORTS (exit 3) before running or classifying a single mutant.
# exit: 0 only if every control passed and every mutant is DETECTED; 1 if some mutant survived; 3 if any control or mutant run is ERROR/INCOMPLETE.
set -u
P=$(cd "$1" && pwd); mkdir -p "$2" "$3"; EV=$(cd "$2" && pwd); WR=$(cd "$3" && pwd); PORT=8794; SRV=
trap '[ -n "$SRV" ] && kill $SRV 2>/dev/null' EXIT
SUM="$EV/mutants-summary.txt"; : > "$SUM"
echo "== runner controls (classifier negative/positive controls)" | tee -a "$SUM"
python3 -I "$P/tests/test_mutant_verdict_7.py" > "$EV/runner-controls.log" 2>&1; rc=$?; tail -1 "$EV/runner-controls.log" | tee -a "$SUM"
[ $rc -eq 0 ] || { echo "runner controls FAILED: no verdict can be trusted" | tee -a "$SUM"; exit 3; }
rm -rf "$WR/mut"; python3 -I "$P/tests/mutants_7.py" "$P" "$WR/mut" || exit 2
MJ="$WR/mut/mutants.json"
serve() { python3 -I -m http.server $PORT --directory "$1" >/dev/null 2>&1 & SRV=$!; sleep 1; }
stop() { kill $SRV 2>/dev/null; wait $SRV 2>/dev/null; SRV=; }
runscn() { # <scenario> <served-dir> <log> <json>   -> sets RC
  rm -f "$4"; rm -rf "$WR/mw"; serve "$2"
  (cd "$P" && ONLY=$1 PS_URL=http://localhost:$PORT/index.html timeout 900 node tests/phase7.test.js tests/fixtures-wav "$WR/mw" "$4" > "$3" 2>&1); RC=$?
  stop; rm -rf "$WR/mw"; }
echo "== controls on the UNMUTATED app (one per scenario used by a mutant)" | tee -a "$SUM"; CTL_BAD=0
# MUT_ONLY="id1 id2" (optional) restricts the run to those mutants and to the controls of their scenarios (used for focused re-runs; the release verification runs ALL mutants)
# The classifier prints the validated list (canonical-safe ids and integer scenarios only: nothing is ever interpolated into code, no word splitting of ids); an unsafe or unknown id aborts with exit 3 before anything runs.
LIST="$WR/mutant-list.tsv"; python3 -I "$P/tests/mutant_verdict_7.py" list "$MJ" "${MUT_ONLY:-}" > "$LIST" 2> "$EV/mutant-list.err" || { cat "$EV/mutant-list.err" | tee -a "$SUM"; echo "mutants.json / MUT_ONLY invalid: ABORTED before any run" | tee -a "$SUM"; exit 3; }
[ -s "$LIST" ] || { echo "no mutant selected: ABORTED" | tee -a "$SUM"; exit 3; }
while read -r scn <&3; do
  runscn "$scn" "$P" "$EV/control-W$scn.log" "$EV/control-W$scn.json"
  python3 -I "$P/tests/mutant_verdict_7.py" control "$MJ" "$scn" "$EV/control-W$scn.log" "$EV/control-W$scn.json" "$RC" | tee -a "$SUM"; [ ${PIPESTATUS[0]} -eq 0 ] || CTL_BAD=$((CTL_BAD+1))   # PIPESTATUS: the exit status of the classifier, not of tee
done 3< <(cut -f2 "$LIST" | sort -nu)
if [ $CTL_BAD -ne 0 ]; then echo "$CTL_BAD control run(s) invalid: ABORTED before any mutant was run or classified (no verdict can be trusted)" | tee -a "$SUM"; echo "TOTAL: 0 mutants classified | control runs invalid: $CTL_BAD" | tee -a "$SUM"; exit 3; fi
echo "== mutants" | tee -a "$SUM"; DET=0; SURV=0; ERR=0
while IFS=$'\t' read -r id scn <&3; do
  runscn "$scn" "$WR/mut/$id" "$EV/$id.log" "$EV/$id.json"
  python3 -I "$P/tests/mutant_verdict_7.py" verdict "$MJ" "$id" "$EV/$id.log" "$EV/$id.json" "$RC" "$EV/control-W$scn.json" | tee -a "$SUM"; v=${PIPESTATUS[0]}
  case $v in 0) DET=$((DET+1));; 1) SURV=$((SURV+1));; *) ERR=$((ERR+1));; esac
done 3< "$LIST"
TOTAL=$((DET+SURV+ERR)); echo "TOTAL: $TOTAL mutants | DETECTED (valid, complete, intended check failed): $DET | SURVIVED or intended check not failed: $SURV | ERROR/INCOMPLETE: $ERR | control runs invalid: $CTL_BAD" | tee -a "$SUM"
[ $ERR -eq 0 ] && [ $CTL_BAD -eq 0 ] || exit 3
[ $SURV -eq 0 ] || exit 1
exit 0
