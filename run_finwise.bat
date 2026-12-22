<<<<<<< HEAD

@echo off
title FinWise AI

cd /d "%~dp0"

echo.
echo ==================================
echo       FINWISE AI
echo   Personal Finance Agent
echo ==================================
echo.

echo Starting Flask Backend...

start "FinWise AI Backend" /min cmd /c "python app.py"

echo Waiting for application...
timeout /t 5 /nobreak >nul

echo Opening FinWise AI Website...

start "" "http://127.0.0.1:5000"

echo.
echo FinWise AI is starting!
echo.
exit
=======

@echo off
title FinWise AI

cd /d "%~dp0"

echo.
echo ==================================
echo       FINWISE AI
echo   Personal Finance Agent
echo ==================================
echo.

echo Starting Flask Backend...

start "FinWise AI Backend" /min cmd /c "python app.py"

echo Waiting for application...
timeout /t 5 /nobreak >nul

echo Opening FinWise AI Website...

start "" "http://127.0.0.1:5000"

echo.
echo FinWise AI is starting!
echo.
exit
>>>>>>> eba46a18137bfa7dd69a3ad5eb718eb88bb00c8a
