import zipfile
from pathlib import Path

def zip_extract():
    general_path = Path(__file__).parent.resolve()
    zip_path = general_path / "data.zip"
    final_path = general_path
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            zf.extractall(final_path)
        print("Извлечено успешно")
    except Exception as e:
        print(f"Произошла ошибка {e}")
        
zip_extract()