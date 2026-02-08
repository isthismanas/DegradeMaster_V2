import os
import requests
import zipfile
import torch
from urllib.parse import urlparse

class DataHandler:
    _dataset = {'PROTAC-8K': 'https://zenodo.org/records/14715718/files/PROTAC-8K.zip?download=1'}

    @classmethod
    def download_dataset(cls, download_directory: str, dataset_name: str):
        os.makedirs(dataset_name, exist_ok=True)
        dataset_url = cls._dataset[dataset_name]

        parsed_url = urlparse(dataset_url)
        filename = os.path.basename(parsed_url.path)
        save_path = os.path.join(download_directory, filename)
        if os.path.exists(save_path):
            return save_path

        response = requests.get(dataset_url)
        response.raise_for_status

        with open(save_path, 'wb') as f:
            f.write(response.content)

        return save_path

    @classmethod
    def extract_dataset(cls, save_path: str, directory: str):
        os.makedirs(directory, exist_ok=True)

        with zipfile.ZipFile(save_path, 'r') as zip_ref:
            zip_ref.extractall(directory)

        return os.path.abspath(directory)
         