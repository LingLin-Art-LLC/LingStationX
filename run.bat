@echo off
rem LingStationX launcher: prefers the release build of ling, falls back to debug.
rem Everything the program prints (including errors) is kept in lingstation.log, and panics in lingstation_crash.log,
rem so a crash that closes the window still leaves its reason behind. If it exits with an error the log is shown here.
setlocal
set ROOT=%~dp0
set LING=%ROOT%..\ling\target\release\ling.exe
if not exist "%LING%" set LING=%ROOT%..\ling\target\debug\ling.exe
if not exist "%LING%" (
  echo Could not find ling.exe. Build it first:  cd ..\ling ^&^& cargo build --release --bin ling
  exit /b 1
)
cd /d "%ROOT%"
set RUST_BACKTRACE=1
"%LING%" run --interp ling\main.ling %* > "%ROOT%lingstation.log" 2>&1
if errorlevel 1 (
  echo LingStationX stopped with an error ^(exit code %errorlevel%^). The last lines of lingstation.log:
  powershell -NoProfile -Command "Get-Content -Tail 40 '%ROOT%lingstation.log'"
  if exist "%ROOT%lingstation_crash.log" echo See also lingstation_crash.log
  pause
)
