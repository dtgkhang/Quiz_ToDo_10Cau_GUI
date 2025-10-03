@echo off
REM Build Windows .exe (run this on Windows)
setlocal
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py -m PyInstaller --name QuizPyQt ^
    --onefile --noconsole ^
    --add-data "quiz_ui.ui;." ^
    main.py
echo.
echo Build done. Find exe in the dist folder.
endlocal
