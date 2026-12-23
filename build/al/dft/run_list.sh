#!/bin/bash
# usage: run_list.sh WORK_DIR NAME [NAME ...]   (runs NAME.in in order, skipping finished ones; needs Quantum ESPRESSO 7.6 in PATH)
cd "$1" || exit 1; shift
for n in "$@"; do
  if grep -q "JOB DONE" "$n.out" 2>/dev/null; then continue; fi
  t0=$(date +%s)
  mpirun --allow-run-as-root -np 4 pw.x -nk 4 -in "$n.in" > "$n.out" 2> "$n.err"
  echo "$n $(( $(date +%s) - t0 )) s $(grep -c 'JOB DONE' $n.out)" >> times.log
  rm -rf "tmp_$n"
done
echo LISTDONE >> times.log
