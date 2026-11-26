@echo off
title FileHub PDF Studio
if exist "dist\FileHub-PDF-Studio\FileHub-PDF-Studio.exe" (
    echo Launching FileHub PDF Studio Standalone Executable...
    start "" "dist\FileHub-PDF-Studio\FileHub-PDF-Studio.exe"
) else (
    echo Starting FileHub PDF Studio with Python...
    python run.py
    if %errorlevel% neq 0 (
        echo.
        echo Application exited with error code %errorlevel%.
        pause
    )
)
