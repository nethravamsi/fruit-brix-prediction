# Predicting Fruit Brix from Multispectral Readings

## 1. Project Overview

This project investigates the prediction of fruit Brix (total soluble solids) from multispectral readings. It covers three fruit datasets: apple, guava and mango.

The project combines spectral data exploration, preprocessing, regression modelling, validation and prediction-pipeline development. The validation strategy differs between datasets because their available sample identifiers differ.

### Dataset summary

| Fruit | Observations | Varieties | Validation |
|---|---:|---|---|
| Apple | 1,750 | 4 | Consecutive-group holdout |
| Guava | 324 | Multiple | Five-fold physical-fruit GroupKFold |
| Mango | 116 | Multiple | Five-fold physical-fruit GroupKFold |

The combined Guava and Mango dataset contains 440 subsamples from 212 physical fruits: 159 guava fruits and 53 mango fruits.

The Apple dataset contains Red Delicious, Gala, Royal Gala and Fiji observations. It does not provide confirmed physical-fruit identifiers.

## 2. Data and Preprocessing

### Apple

The Apple dataset contains 1,750 observations and 18 spectral features, covering wavelengths from approximately 410 nm to 940 nm. The target variable is measured Brix, and variety information is available for four classes.

The dataset was examined for missing values, repeated spectral readings, Brix distribution and variety distribution. One missing spectral value was handled using median imputation within the modelling pipeline.

### Guava and Mango

The Guava and Mango dataset contains 440 subsamples from 212 physical fruits. Each sample contains 18 spectral channels.

White and dark reference readings were matched to samples using device, channel and timestamp information. White-reference correction was used to construct the final spectral features:

\[
X_{\mathrm{corrected}}=-\log_{10}\left(\frac{I_{\mathrm{sample}}}{I_{\mathrm{white}}}\right)
\]

The preprocessing pipeline retains sample metadata and reference-file provenance.

The prediction pipeline was tested by reconstructing spectral features from an original raw sample CSV. The maximum difference between reconstructed and original features was 0.0.

## 3. Validation Strategy

Validation was selected according to the identifiers available in each dataset.

### Apple

A group-based holdout split was constructed using consecutive observations with the same Brix value and variety as groups.

The split contained:
- Training observations: 1,396
- Testing observations: 354
- Groups shared between training and testing: 0

These groups are based on consecutive dataset ordering and changes in Brix or variety. They are not verified physical-fruit identifiers. Consequently, this evaluation must not be described as physical-fruit-level validation.

Some Brix values in the test set were absent from the training set. This limits the model's ability to predict previously unseen target values.

### Guava and Mango

Five-fold GroupKFold cross-validation was used, with physical fruit identity as the grouping variable. Subsamples from the same physical fruit were therefore kept within the same fold.

Held-out samples by fold:

| Fruit | Fold 1 | Fold 2 | Fold 3 | Fold 4 | Fold 5 |
|---|---:|---:|---:|---:|---:|
| Guava | 65 | 64 | 65 | 65 | 65 |
| Mango | 24 | 24 | 24 | 22 | 22 |

## 4. Models and Experiments

### Apple

Experiments included:
- Partial Least Squares (PLS) regression with different component counts.
- Random Forest regression.
- Variety-specific PLS models.
- Weighted training experiments.
- Nearest-neighbour and repeated-spectrum diagnostics.
- Group-based holdout evaluation.

The random-row split produced substantially more optimistic results for Random Forest than the group-based split. Identical or highly similar spectral readings across random training and test partitions were investigated as a possible source of optimistic evaluation.

The group-based PLS result is used as the more cautious reported Apple result. The random-split Random Forest result is not treated as evidence of reliable generalisation.

### Guava and Mango

Three approaches were compared:

- Variety only: prediction using fruit variety information.
- Fruit-balanced: a variety-based baseline with fruit-level balancing.
- Combined: a Partial Least Squares regression model using variety information and spectral features.

## 5. Model Performance

### Apple: group-based holdout

| Model | Test samples | RMSE | MAE | R² |
|---|---:|---:|---:|---:|
| PLS, 14 components | 354 | 1.4857 | 1.2075 | -0.0471 |
| Random Forest | 354 | 1.4875 | 1.1878 | -0.0497 |

The PLS model's negative R² indicates that it did not outperform a test-set mean prediction on this split. The result highlights the difficulty of generalising across the constructed groups and the limitations of the available Apple dataset.

The groups are not confirmed physical fruits, so this result does not establish performance on unseen physical apples.

### Guava

| Model | Samples | RMSE | MAE | R² |
|---|---:|---:|---:|---:|
| Variety only | 324 | 1.600 | 1.244 | 0.478 |
| Fruit-balanced | 324 | 1.596 | 1.241 | 0.480 |
| Combined | 324 | 1.573 | 1.226 | 0.495 |

### Mango

| Model | Samples | RMSE | MAE | R² |
|---|---:|---:|---:|---:|
| Variety only | 116 | 2.644 | 2.102 | 0.734 |
| Fruit-balanced | 116 | 2.648 | 2.106 | 0.734 |
| Combined | 116 | 2.518 | 1.997 | 0.759 |

### Overall Guava and Mango performance

| Model | Samples | RMSE | MAE | R² |
|---|---:|---:|---:|---:|
| Variety only | 440 | 1.931 | 1.470 | 0.873 |
| Fruit-balanced | 440 | 1.930 | 1.469 | 0.873 |
| Combined | 440 | 1.869 | 1.429 | 0.881 |

The overall metrics above refer only to the combined Guava and Mango dataset. They do not include Apple.

Lower RMSE and MAE indicate smaller prediction errors. Higher R² indicates that predictions explain more variation in measured Brix values.

## 6. Diagnostic Analysis

For Guava and Mango, the following plots were generated from held-out predictions:

- `plots/actual_vs_predicted.png`
- `plots/residuals_vs_predicted.png`
- `plots/absolute_error_by_fruit.png`

The actual-versus-predicted plots show that predictions are compressed towards the middle of the observed Brix ranges. This is particularly visible in guava, where predictions form two concentrated bands.

Mango predictions follow the general increase in actual Brix, although errors remain at both lower and higher values.

Apple experiments also examined prediction errors by variety and Brix range, repeated spectral readings and the effect of group-based splitting.

## 7. Discussion and Limitations

The results differ across the three fruit datasets.

For Guava and Mango, the combined model achieved the lowest RMSE among the compared approaches. The improvement over the variety-only baseline was relatively small for guava and more noticeable for mango.

For Apple, the group-based holdout results indicate limited predictive performance. Some test Brix values were absent from training, and the dataset did not provide confirmed physical-fruit identifiers. The constructed groups therefore provide a more cautious split than a random row split, but cannot establish generalisation to unseen physical fruits.

Other limitations include:

- Limited physical-fruit counts, particularly for mango and less common varieties.
- Multiple subsamples from individual fruits in the Guava and Mango dataset.
- Different validation strategies across the three datasets.
- Apple model performance that remains weak under the group-based holdout.
- Prediction errors across the observed Brix range, especially at the extremes.
- The need for additional independently collected samples and external validation.

## 8. Conclusion

This project investigates multispectral Brix prediction across apple, guava and mango datasets.

The Guava and Mango experiments demonstrate a reproducible preprocessing and modelling workflow evaluated using physical-fruit-grouped cross-validation. Combining variety information with spectral features improved the reported metrics compared with the variety-only baseline.

The Apple experiments provide a separate modelling and validation study. Their results highlight the challenges of repeated spectral observations, group-based evaluation and the absence of confirmed physical-fruit identifiers.

Together, the three datasets provide a broader investigation of multispectral fruit-quality prediction and establish a foundation for further work using larger datasets and independently verified fruit identities.
