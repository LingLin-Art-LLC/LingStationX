@echo off
rem LingStationX launcher. Finds a `ling` build that has what LingStationX needs and runs the app with it.
rem   needs:  the audio engine + pixel toolkit (daw_*, px_*)            -> tools\probe_daw.ling
rem   wants:  the language-model builtins for Qwen / AI (llm_*)          -> tools\probe_llm.ling   (without them AI is switched off, the app still runs)
rem Candidates, best first: a fresh build in ..\ling, the copy kept next to this app (bin\ling-lsx.exe), then older builds.
rem A plain `cargo build --release --bin ling` has no llm builtins, which used to crash the app on "unknown function 'llm_load'";
rem the copy in bin\ is what keeps this working after such a build. To refresh it:
rem     cd ..\ling && cargo build --release --features llm --bin ling      then copy target\release\ling.exe to bin\ling-lsx.exe
rem Set LSX_VERBOSE=1 to see which build was chosen.
rem Everything the program prints (including errors) is kept in lingstation.log, and panics in lingstation_crash.log,
rem so a crash that closes the window still leaves its reason behind. If it exits with an error the log is shown here.
setlocal
set ROOT=%~dp0
set LING=
set FALLBACK=
set AIFLAG=
for %%C in ("%ROOT%..\ling\target\release\ling.exe" "%ROOT%bin\ling-lsx.exe" "%ROOT%..\ling\target\release\ling.pre-web.exe" "%ROOT%..\ling\target\release\ling-web.exe" "%ROOT%..\ling\target\debug\ling.exe") do call :try "%%~C"
if not defined LING if defined FALLBACK (
  set "LING=%FALLBACK%"
  set AIFLAG=--no-ai
  echo No ling build with the language-model builtins was found, so AI is switched off.
  echo To get it back:  cd ..\ling ^&^& cargo build --release --features llm --bin ling
)
if not defined LING (
  echo Could not find a ling.exe that has the LingStationX audio engine. Build one:  cd ..\ling ^&^& cargo build --release --features llm --bin ling
  pause
  exit /b 1
)
if defined LSX_VERBOSE echo Using: %LING% %AIFLAG%
cd /d "%ROOT%"
set RUST_BACKTRACE=1
"%LING%" run --interp ling\main.ling %AIFLAG% %* > "%ROOT%lingstation.log" 2>&1
if errorlevel 1 (
  echo LingStationX stopped with an error ^(exit code %errorlevel%^). The last lines of lingstation.log:
  powershell -NoProfile -Command "Get-Content -Tail 40 '%ROOT%lingstation.log'"
  if exist "%ROOT%lingstation_crash.log" echo See also lingstation_crash.log
  pause
)
exit /b 0

:try
if defined LING exit /b 0
if not exist "%~1" exit /b 0
"%~1" run --interp "%ROOT%tools\probe_daw.ling" >nul 2>&1
if errorlevel 1 exit /b 0
"%~1" run --interp "%ROOT%tools\probe_llm.ling" >nul 2>&1
if errorlevel 1 (
  if not defined FALLBACK set "FALLBACK=%~1"
  exit /b 0
)
set "LING=%~1"
exit /b 0
