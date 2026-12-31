# Predicting Fruit Brix from Multispectral Readings



A machine learning project that investigates the prediction of fruit Brix (total soluble solids) from multispectral readings, focusing on guava and mango samples.



## Project Overview



Brix is an indicator of the soluble solids content of fruit and is commonly used to assess fruit quality and ripeness.



This project develops a preprocessing and machine learning pipeline to predict Brix values using multispectral sensor readings.



The main dataset contains:



- **440 subsamples**

- **212 physical fruits**

- **324 guava subsamples** from 159 fruits

- **116 mango subsamples** from 53 fruits

- **18 spectral channels** covering approximately 410–940 nm



The project also includes a separate exploratory analysis of an apple dataset.



## Project Workflow



1\. Load raw multispectral sample readings and reference measurements.

2\. Match each sample with eligible white and dark reference readings using device, channel and timestamp information.

3\. Apply white-reference correction to the spectral readings.

4\. Prepare spectral features and fruit variety information.

5\. Train and evaluate regression models.

6\. Compare model performance using fruit-grouped cross-validation.

7\. Save the final models and provide a prediction interface for new raw CSV samples.



### Spectral preprocessing



The main prediction pipeline uses white-reference correction:



\\\[

X\_{\\text{corrected}}=-\\log\_{10}\\left(\\frac{I\_{\\text{sample}}}{I\_{\\text{white}}}\\right)

\\]



where:



- \\(I\_{\\text{sample}}\\) is the measured sample intensity.

- \\(I\_{\\text{white}}\\) is the corresponding white-reference intensity.



The corrected readings are used as spectral features.



## Validation Strategy



The main Guava/Mango experiments use **five-fold GroupKFold cross-validation**.



Physical fruit identity is used as the grouping variable. This ensures that subsamples from the same physical fruit do not appear in both training and validation folds.



Three approaches were compared:



- **Variety only:** Uses fruit variety information as the prediction baseline.

- **Fruit-balanced:** Uses a variety-based baseline with fruit-level balancing.

- **Combined:** Combines variety information and spectral features using a Partial Least Squares (PLS) regression pipeline.



## Model Performance



The following results are from the final project report.



### Guava



| Model | RMSE | MAE | R² |

|---|---:|---:|---:|

| Variety only | 1.600 | 1.244 | 0.478 |

| Fruit-balanced | 1.596 | 1.241 | 0.480 |

| Combined | **1.573** | **1.226** | **0.495** |



### Mango



| Model | RMSE | MAE | R² |

|---|---:|---:|---:|

| Variety only | 2.644 | 2.102 | 0.734 |

| Fruit-balanced | 2.648 | 2.106 | 0.734 |

| Combined | **2.518** | **1.997** | **0.759** |



The combined model achieved the lowest RMSE and MAE for both fruit types.



The improvement was relatively modest for guava and more noticeable for mango. These results indicate that spectral features provide additional predictive information beyond variety alone.



## Diagnostic Visualisations



The following plots are available in `deliverables/plots/`.



### Actual vs Predicted



Compares measured Brix values against model predictions.



!\[Actual vs Predicted](deliverables/plots/actual\_vs\_predicted.png)



### Residuals vs Predicted



Shows prediction residuals against predicted Brix values.



!\[Residuals vs Predicted](deliverables/plots/residuals\_vs\_predicted.png)



### Absolute Error by Fruit



Displays the absolute prediction errors across individual fruits.



!\[Absolute Error by Fruit](deliverables/plots/absolute\_error\_by\_fruit.png)



## Repository Structure



```text

fruit-brix-prediction/

│

├── data/

│   ├── raw/                  # Raw datasets (kept locally)

│   └── processed/

│       ├── fruit\_spectral\_data.csv

│       └── fruit\_spectral\_data\_corrected.csv

│

├── deliverables/

│   ├── final\_project\_report.md

│   ├── heldout\_predictions.csv

│   ├── metrics\_by\_fruit.csv

│   ├── overall\_metrics.csv

│   ├── sample\_analysis.csv

│   └── plots/

│       ├── absolute\_error\_by\_fruit.png

│       ├── actual\_vs\_predicted.png

│       └── residuals\_vs\_predicted.png

│

├── models/

│   └── final\_brix\_models.joblib

│

├── notebooks/

│   └── 01\_data\_exploration.ipynb

│

├── src/

│   ├── data\_loader.py

│   ├── inspect\_dataset.py

│   ├── prediction.py

│   └── preprocessing.py

│

└── README.md

```



## Running the Prediction Pipeline



### Requirements



- Python 3.12 or compatible Python environment

- NumPy

- Pandas

- Scikit-learn

- Joblib



Install the core dependencies:



```bash

pip install numpy pandas scikit-learn joblib

```



### Data requirements



The raw sample CSV and corresponding white-reference CSV files are required for predictions.



Place the raw datasets in the expected local directory:



```text

data/raw/organized\_fruit\_csvs/

```



The reference files should be available under:



```text

data/raw/organized\_fruit\_csvs/reference/

```



Raw datasets are not included in this repository.



### Make a prediction



Run the prediction script from the project root:



```bash

python src/prediction.py --file "path/to/sample.csv" --fruit Guava --variety "Red guava"

```



For mango:



```bash

python src/prediction.py --file "path/to/sample.csv" --fruit Mango --variety "Neelam"

```



The script processes the raw sample readings, applies the reference correction, loads the saved model and prints the predicted Brix value.



## Apple Dataset: Exploratory Analysis



A separate exploratory analysis was conducted using an apple dataset containing 1,750 observations across four varieties:



- Red Delicious

- Gala

- Royal Gala

- Fiji



Experiments included Partial Least Squares regression, Random Forest regression and group-based evaluation.



The apple experiments are exploratory and are separate from the final Guava/Mango prediction pipeline.



**Important validation limitation:** The apple dataset did not provide confirmed physical fruit identifiers. Consecutive groups based on changes in Brix value or variety were used for a group-based split, but these groups must not be interpreted as verified physical fruit identities. Therefore, the apple results do not establish fruit-level generalisation.



## Limitations and Future Work



- The dataset contains a limited number of physical fruits, particularly for mango and less common varieties.

- Multiple subsamples are available from individual fruits, so sample-level and fruit-level performance should be interpreted carefully.

- The prediction model requires additional validation on independently collected fruits.

- The diagnostic plots indicate that predictions do not capture the full observed Brix range equally well.

- More samples across different varieties, maturity levels and Brix ranges could improve generalisation.

- Further testing is required before practical deployment.



## Conclusion



This project demonstrates an end-to-end workflow for processing multispectral fruit readings and predicting Brix values.



Fruit-grouped cross-validation showed that combining spectral information with variety data improved the reported prediction metrics compared with a variety-only baseline for both guava and mango.



The project provides a reproducible foundation for further research into multispectral fruit-quality prediction.



---



**Technologies:** Python · Pandas · NumPy · Scikit-learn · PLS Regression · Jupyter Notebook · Joblib

