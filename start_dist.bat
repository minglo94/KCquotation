@echo off
chcp 65001 >nul
echo 口頭報價表填寫工具 啟動中...
echo.
echo 請在瀏覽器開啟: http://localhost:5000
echo 按 Ctrl+C 可停止
echo.
cd /d "%~dp0"
start "" http://localhost:5000
"報價表填寫工具.exe"
