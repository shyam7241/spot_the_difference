#!/bin/bash
# Full pipeline: render ep4-50 (4 workers), then upload all ep4-50
set -e
DIR="$HOME/Documents/spot_the_difference"
PYTHON="/Users/shyam/app/venv/bin/python"
LOG="$DIR/pipeline_logs/pipeline_run.log"
mkdir -p "$DIR/pipeline_logs"

echo "======================================" | tee -a "$LOG"
echo "Pipeline start: $(date)" | tee -a "$LOG"
echo "Phase 1: Render ep4-50 (4 workers)" | tee -a "$LOG"
echo "======================================" | tee -a "$LOG"

cd "$DIR"
$PYTHON render_batch.py --start 4 --end 50 --workers 4 2>&1 | tee -a "$LOG"

echo "" | tee -a "$LOG"
echo "======================================" | tee -a "$LOG"
echo "Phase 2: Upload ep4-50 ($(date))" | tee -a "$LOG"
echo "======================================" | tee -a "$LOG"

$PYTHON run_all.py --upload-only --start 4 --end 50 2>&1 | tee -a "$LOG"

echo "" | tee -a "$LOG"
echo "ALL DONE: $(date)" | tee -a "$LOG"
