@echo off
REM REECH CENTER - MASTER AUTOMATION LOOP
REM Orchestrates Business SaaS Discovery, RBI Backtests, and Git Versioning

echo [REECH CENTER] Running AI SaaS Discovery & Game Theory Deep Truth...
python scripts\reech_business_loop.py

echo [REECH CENTER] Running Moon Dev RBI Backtests...
python scripts\backtest_rbi_engine.py

echo [REECH CENTER] Committing to Git...
git add .
git commit -m "AUTO-LOOP: Database Evolved and Game Theory Metrics Updated"

echo [REECH CENTER] AUTO-LOOP EXECUTION COMPLETE.
