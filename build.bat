@echo off
chcp 65001 >nul
echo.
echo  ╔══════════════════════════════════════════╗
echo  ║   Сборка Навигатора субсидий в EXE       ║
echo  ╚══════════════════════════════════════════╝
echo.

:: Проверяем Python
python --version >nul 2>&1
if errorlevel 1 (
    echo  [ОШИБКА] Python не найден.
    echo  Скачай с https://python.org и установи, отметив "Add to PATH"
    pause
    exit /b 1
)

echo  [1/3] Установка зависимостей...
pip install flask pyinstaller --quiet --disable-pip-version-check
if errorlevel 1 (
    echo  [ОШИБКА] Не удалось установить зависимости
    pause
    exit /b 1
)

echo  [2/3] Сборка EXE (займёт ~60 секунд)...
pyinstaller ^
  --onefile ^
  --console ^
  --name "Navigator" ^
  --add-data "templates;templates" ^
  --add-data "static;static" ^
  --hidden-import flask ^
  --hidden-import werkzeug ^
  --hidden-import jinja2 ^
  --hidden-import click ^
  --hidden-import itsdangerous ^
  app.py

if errorlevel 1 (
    echo.
    echo  [ОШИБКА] Сборка не удалась. Проверь вывод выше.
    pause
    exit /b 1
)

echo.
echo  [3/3] Готово!
echo.
echo  ┌─────────────────────────────────────────────┐
echo  │  EXE: dist\Navigator.exe                    │
echo  │                                             │
echo  │  Передай этот файл кому угодно.             │
echo  │  Python устанавливать не нужно.             │
echo  │  Двойной клик → браузер откроется сам.      │
echo  └─────────────────────────────────────────────┘
echo.
pause
