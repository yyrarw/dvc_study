from minio import Minio
from pathlib import Path


def download_zip_from_minio():
    client = Minio(
        "85.239.47.84:9000",
        access_key="Kuprijanov",
        secret_key="VeryLongRandomSecret123",
        secure=False,
    )
    
    general_path = Path(__file__).parent.resolve()
    bucket_name = "mlops-data"
    object_name = "lesson4_data/data.zip"
    local_name = general_path / "data.zip"
    
    try:
        client.fget_object(bucket_name, object_name, local_name)
        print(f"Файл {object_name} успешно скачен")
    except Exception as e:
        print(f"Ошибка {e}")
        

download_zip_from_minio()

