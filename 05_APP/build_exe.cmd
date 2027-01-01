@echo off
REM Rebuild EnfusionDB.exe (standalone offline search app). Needs: pip install pyinstaller
cd /d "%~dp0"
python -m PyInstaller --onefile --name EnfusionDB ^
  --add-data "%~dp0index.html;." ^
  --paths "%~dp0..\04_TOOLS" --hidden-import prefab_builder --hidden-import query_api --hidden-import project_scaffolder ^
  --distpath "%~dp0" --workpath "%~dp0build_tmp" --specpath "%~dp0build_tmp" ^
  --noconfirm server.py
rmdir /s /q "%~dp0build_tmp" 2>nul
echo.
echo Done: %~dp0EnfusionDB.exe
