@echo off
title KoomaConnect Bridge
cd /d "%~dp0"
pwsh -NoProfile -ExecutionPolicy Bypass -File "%~dp0bridge\kelola_bridge.ps1" -Aksi cek
if %errorlevel%==3 (
  echo.
  echo   Bridge KoomaConnect SUDAH menyala.
  echo   Untuk menyalakan ulang: jalankan Matikan_KoomaConnect.bat dulu, lalu file ini lagi.
  echo.
  pause
  exit /b
)
where python >nul 2>nul
if %errorlevel%==0 (
  python bridge\koomaconnect_bridge.py %*
  goto selesai
)
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 bridge\koomaconnect_bridge.py %*
  goto selesai
)
echo Python tidak ditemukan. Pasang Python 3.9 atau lebih baru dari python.org lalu jalankan lagi.
:selesai
echo.
pause
