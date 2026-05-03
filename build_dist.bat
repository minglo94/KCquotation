@echo off
chcp 65001 >nul
echo ============================================
echo  口頭報價表填寫工具 - 打包成獨立執行檔
echo ============================================
echo.

cd /d "%~dp0"

:: Check PyInstaller
python -c "import PyInstaller" 2>nul
if errorlevel 1 (
    echo 安裝 PyInstaller...
    python -m pip install pyinstaller
)

echo.
echo 正在打包...
python -m PyInstaller ^
  --onedir ^
  --name "報價表填寫工具" ^
  --add-data "templates;templates" ^
  --add-data "template_base.docx;." ^
  --hidden-import flask ^
  --hidden-import docx ^
  --hidden-import anthropic ^
  --hidden-import dotenv ^
  --noconfirm ^
  app.py

echo.
if exist "dist\報價表填寫工具\報價表填寫工具.exe" (
    echo 打包成功！
    echo 輸出資料夾: dist\報價表填寫工具\
    echo.
    echo 分發給同事時：
    echo   1. 複製整個 dist\報價表填寫工具\ 資料夾
    echo   2. 雙擊 start.bat 或 報價表填寫工具.exe 啟動
    echo   3. 瀏覽器開啟 http://localhost:5000

    :: Copy start.bat into dist folder
    copy start_dist.bat "dist\報價表填寫工具\啟動報價工具.bat" >nul
    echo.
    echo 已加入 啟動報價工具.bat 到輸出資料夾。
) else (
    echo 打包失敗，請查看以上錯誤訊息。
)

pause
