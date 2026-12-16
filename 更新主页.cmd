@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (
  python tools\generate.py && python tools\check.py
) else (
  py -3 tools\generate.py && py -3 tools\check.py
)
if errorlevel 1 (
  echo Please check the error above before committing.
  pause
  exit /b 1
)
echo Done. Preview index.html and ch\index.html before pushing.
pause
