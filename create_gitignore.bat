@echo off
setlocal enabledelayedexpansion

REM ---- Target folder: first argument, or current directory ----
set "TARGET=%~1"
if "%TARGET%"=="" set "TARGET=%CD%"
cd /d "%TARGET%" || (echo Cannot enter %TARGET% & goto :end)

set "GI=%TARGET%\.gitignore"

REM ---- Locate git.exe (PATH first, then GitHub Desktop's bundled git) ----
set "GIT="
for /f "delims=" %%g in ('where git 2^>nul') do if not defined GIT set "GIT=%%g"
if not defined GIT (
    for /d %%d in ("%LOCALAPPDATA%\GitHubDesktop\app-*") do (
        if exist "%%d\resources\app\git\cmd\git.exe" set "GIT=%%d\resources\app\git\cmd\git.exe"
    )
)
if not defined GIT (
    echo ERROR: git.exe not found. Install Git or open the project once in GitHub Desktop.
    goto :end
)
echo Using git: %GIT%
echo.

REM ---- 1. Create .gitignore ----
if exist "%GI%" (
    echo .gitignore already exists: %GI%
    choice /C YN /M "Overwrite it"
    if errorlevel 2 (
        echo Keeping existing .gitignore.
        goto :skip_gitignore
    )
)

> "%GI%" (
    echo # Python
    echo __pycache__/
    echo *.py[cod]
    echo *.so
    echo build/
    echo dist/
    echo *.egg-info/
    echo .venv/
    echo venv/
    echo env/
    echo .env
    echo.
    echo # IDE / OS
    echo .idea/
    echo .vscode/
    echo .DS_Store
    echo Thumbs.db
    echo desktop.ini
    echo.
    echo # Logs
    echo *.log
    echo.
    echo # ML model files
    echo *.pt
    echo *.pth
    echo *.ckpt
    echo *.bin
    echo *.onnx
    echo *.h5
    echo *.safetensors
    echo *.pkl
    echo *.joblib
    echo.
    echo # Training data / outputs
    echo data/
    echo datasets/
    echo checkpoints/
    echo runs/
    echo wandb/
    echo .ipynb_checkpoints/
)
echo Created %GI%
echo.

:skip_gitignore

REM ---- 2. Untrack files that are now ignored (keeps them on disk) ----
set "UNTRACKED=0"
for /f "delims=" %%f in ('"%GIT%" ls-files -ci --exclude-standard') do (
    "%GIT%" rm --cached --quiet "%%f"
    set /a UNTRACKED+=1
)
if !UNTRACKED! GTR 0 (
    echo Untracked !UNTRACKED! ignored file^(s^). They remain on disk.
) else (
    echo No tracked files matched the .gitignore rules.
)
echo.

REM ---- 3. Stage, commit, push ----
"%GIT%" add "%GI%" 2>nul
"%GIT%" diff --cached --quiet
if errorlevel 1 (
    "%GIT%" commit -m "Add .gitignore and untrack ignored files"
    if errorlevel 1 (
        echo Commit failed. Check the messages above.
        goto :end
    )
) else (
    echo Nothing to commit.
)
echo.

echo Pushing to origin...
"%GIT%" push
if errorlevel 1 (
    echo.
    echo Push failed. Common causes:
    echo   - Repo has not been published to GitHub yet ^(use GitHub Desktop: Publish repository^).
    echo   - No upstream branch set. Try: git push -u origin HEAD
)

:end
echo.
pause
endlocal