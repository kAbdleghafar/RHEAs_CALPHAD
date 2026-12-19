#!/bin/bash
# Run the QE inputs in order (references, V-Laves set, calibration compounds, W set).
# usage: run_all.sh WORK_DIR   (inputs already copied there with PSEUDO_DIR substituted)
cd "$1" || exit 1
ORDER="V_bcc Nb_bcc Ta_bcc Cr_bcc W_bcc Ti_bcc Zr_bcc Hf_bcc Ti_hcp Zr_hcp Hf_hcp
V2Zr V2Nb V2Ti V2Hf V4ZrNb V4ZrTi V4HfNb V4HfTi
V2Ta Cr2Ta Cr2Nb Cr2Zr Cr2Hf Cr2Ti W2Hf W2Zr
W2Ta W2Nb Cr2W V2W Cr2W2Ta2 V2W2Ta2"
for n in $ORDER; do
  if grep -q "JOB DONE" "$n.out" 2>/dev/null; then continue; fi
  t0=$(date +%s)
  mpirun --allow-run-as-root -np 4 pw.x -nk 4 -in "$n.in" > "$n.out" 2> "$n.err"
  echo "$n $(( $(date +%s) - t0 )) s $(grep -c 'JOB DONE' $n.out)" >> times.log
  rm -rf "tmp_$n"
done
echo ALLDONE >> times.log
