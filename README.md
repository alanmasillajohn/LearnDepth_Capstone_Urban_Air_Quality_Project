# Urban Air Quality Category Prediction

## Dataset
Kaggle: Air Quality and Pollution Assessment
https://www.kaggle.com/datasets/mujtabamatin/air-quality-and-pollution-assessment

The dataset contains 5,000 records and four target classes:
Good, Moderate, Poor and Hazardous.

## Important scope note
The Kaggle dataset used for this project contains temperature, humidity and pollutant/demographic variables, but it does not contain a wind-speed or wind-direction field. The project therefore does not invent a wind feature.

## Files
- Urban_Air_Quality.ipynb — complete beginner notebook
- README.md
- app.py — simple Streamlit prototype
- requirements.txt — required Python packages
- Urban_Air_Quality_Project_Report.pdf — technical report
- Urban_Air_Quality_Project_Presentation.pdf — black-and-white presentation

## Run the notebook
1. Put `Updated_Pollution_Dataset.csv` in the notebook folder.
2. Install requirements:
   `pip install -r requirements.txt`
3. Open Jupyter Notebook.
4. Run the cells from top to bottom.
5. The notebook saves `air_quality_decision_tree_pipeline.pkl`.

## Run Streamlit
`streamlit run app.py`

This is an educational prototype, not a production environmental or health advisory system.
