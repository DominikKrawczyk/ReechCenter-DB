#!/bin/bash
# REECH CENTER - MASTER AUTOMATION LOOP
# Orchestrates Business SaaS Discovery, RBI Backtests, and Git Versioning

echo "[REECH CENTER] Running AI SaaS Discovery & Game Theory Deep Truth..."
python3 /mnt/e/ReechCenter_DB/scripts/reech_business_loop.py

echo "[REECH CENTER] Running Moon Dev RBI Backtests..."
python3 /mnt/e/ReechCenter_DB/scripts/backtest_rbi_engine.py

echo "[REECH CENTER] Overriding WSL Permissions & Committing to Git..."
powershell.exe -Command "cd E:\ReechCenter_DB; git add .; git commit -m 'AUTO-LOOP: Database Evolved and Game Theory Metrics Updated'"

echo "[REECH CENTER] AUTO-LOOP EXECUTION COMPLETE."
