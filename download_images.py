from minio import Minio
from pathlib import Path


def download_image_from_minio():
    client = Minio(
        "85.239.47.84:9000",
        access_key="Kuprijanov",
        secret_key="VeryLongRandomSecret123",
        secure=False,
    )
    
    general_path = Path(__file__).parent.resolve() / "data/"
    bucket_name = "mlops-data"
    object_name_1 = "lesson4_data/add_image_1.jpg"
    object_name_2 = "lesson4_data/add_image_2.jpg"
    
    object_names = [object_name_1, object_name_2]
    
    try:
        for number, object_name in enumerate(object_names, start=1):
            local_name = general_path / f"add_image_{number}.jpg"
            client.fget_object(bucket_name, object_name, local_name)
            print(f"Файл {object_name} успешно скачен")
    except Exception as e:
        print(f"Ошибка {e}")
        

download_image_from_minio()

