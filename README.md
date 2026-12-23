# SmartCafeteria

Machine learning based campus cafeteria food demand prediction system.

## Project files

- `SmartCafeteria_ML.ipynb` - cleaned machine learning notebook
- `app.py` - Streamlit dashboard
- `cafeteria_food_demand_model.pkl` - trained model pipeline used by the dashboard
- `requirements.txt` - required Python packages
- `data/cafeteria_survey.csv` - exported Google Forms survey dataset

## Dataset

Place the final 527-response CSV file inside the `data` folder and rename it:

`cafeteria_survey.csv`

## Run the notebook

Open `SmartCafeteria_ML.ipynb` in Jupyter Notebook or VS Code and run the cells from top to bottom.

## Run the dashboard

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Then start Streamlit:

```bash
python -m streamlit run app.py
```

The `.pkl` file is the saved trained machine-learning pipeline. Do not delete it because `app.py` loads it to make predictions without retraining the notebook.

## Final model

The final deployment uses a tuned Random Forest classifier with preprocessing included in the saved pipeline.
