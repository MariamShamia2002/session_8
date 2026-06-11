import kaggle

kaggle.api.authenticate()

kaggle.api.dataset_download_files(
    'shivamb/netflix-shows',
    path='data/raw/',
    unzip=True
)

print("Dataset downloaded.")