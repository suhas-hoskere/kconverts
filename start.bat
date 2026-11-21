@echo off
title FileHub PDF Studio
echo Starting FileHub PDF Studio (100%% Offline)...
python run.py
if %errorlevel% neq 0 (
    echo.
    echo Application exited with error code %errorlevel%.
    pause
)
