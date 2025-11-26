@echo off
pip install poetry pyinstaller

poetry run pyinstaller --noconfirm --onefile --windowed --name pipeline-finder pipeline_value_finder/ui/ui_main.py

echo Build complete!
