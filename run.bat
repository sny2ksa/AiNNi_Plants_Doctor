@echo off
title AiNNi Plants Doctor
echo.
echo ========================================
echo 🌸🌿🌺 AiNNi Plants Doctor 🌺🌿🌸
echo ========================================
echo.
echo Mecatron Engineering Consultants
echo.
echo ========================================
echo.

echo Checking Python version...
python --version
echo.

echo Installing/updating dependencies...
python install.py
echo.

echo Starting AiNNi Plants Doctor...
python app.py
pause