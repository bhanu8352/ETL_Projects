IMDB Top 1000 ETL Pipeline
This project demonstrates a simple ETL (Extract, Transform, Load) process using Python and Pandas, applied to the IMDB Top 1000 Movies dataset.
Overview:
.Extract : Reads a raw CSV data file 
.Transform : Cleans columns such as Gross (conversts to float64), handles missing data and duplicates
.load: exports the cleaned dataframe to a new CSV file

Project Structure
text
imdb_etl_project/
│
├── imdb_top_1000.csv           # Raw dataset
├── etl_pipeline.py             # Main ETL script
├── imdb_top_1000_cleaned.csv   # Cleaned output (generated)
└── README.md                   # Project description (this file)
How to Run
Clone or download this repository.

Create and activate a virtual environment:

bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install pandas
Run the ETL script:

bash
python etl_pipeline.py
The cleaned data will be saved as imdb_top_1000_cleaned.csv in the same folder.

Features
Cleans and converts the Gross column for numeric analysis

Extracts and converts Released_Year

Removes duplicates and handles missing data

Example queries for analyzing top-grossing movies and ratings

Requirements
Python 3.8+

pandas

Dataset
 https://www.kaggle.com/harshitshankhdhar/eda-on-imdb-movies-datasetc