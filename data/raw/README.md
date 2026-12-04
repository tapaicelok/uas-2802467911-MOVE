# Raw Data — Bronze Layer

## Dataset Information

- Dataset: Divvy Bike-Sharing Trip Data
- Location: Chicago, United States
- Period: January–December 2025
- Format: CSV (ZIP Archive)
- Total Monthly Datasets: 12
- Total Raw Records: 5,552,994

## Official Data Source

https://divvy-tripdata.s3.amazonaws.com/index.html

## Data Acquisition

The complete dataset is not stored in this repository
due to its large file size.

All 12 monthly datasets are automatically downloaded
from the official Divvy data source through the
Automatic Data Ingestion section of the analysis notebook.

## Reproducibility

Run the analysis notebook with USE_GOOGLE_DRIVE = False
to download the dataset and initialize the Bronze Layer
without requiring access to the author's Google Drive.
