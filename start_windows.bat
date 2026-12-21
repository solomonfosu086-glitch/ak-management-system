@echo off
REM Double-click to start the School Management System (with sample data on first run: add --demo)
cd /d "%~dp0"
python run.py %*
pause
