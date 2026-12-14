@echo off
title Matikan KoomaConnect
pwsh -NoProfile -ExecutionPolicy Bypass -File "%~dp0bridge\kelola_bridge.ps1" -Aksi matikan
echo.
pause
