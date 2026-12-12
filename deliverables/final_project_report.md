# Predicting Fruit Brix from Multispectral Readings

## 1. Project Overview

This project investigates the prediction of fruit Brix values
(total soluble solids) using multispectral readings from guava
and mango samples.

The dataset contains 440 subsamples collected from 212
physical fruits: 324 guava subsamples from 159 fruits and
116 mango subsamples from 53 fruits.

## 2. Data and Preprocessing

The spectral dataset contains 18 channels, covering wavelengths
from approximately 410 nm to 940 nm.

White and dark reference readings were used in the preprocessing
pipeline to produce corrected spectral features. Sample metadata
and reference-file provenance were retained.

The prediction pipeline was tested by reconstructing spectral
features from an original raw sample CSV. The maximum difference
between reconstructed and original features was 0.0.

## 3. Validation Strategy

Five-fold GroupKFold cross-validation was used. Physical fruits
were treated as groups so that subsamples from the same fruit
were not split between training and held-out data.

### Held-out samples by fold

| fruit_type | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Guava | 65 | 64 | 65 | 65 | 65 |
| Mango | 24 | 24 | 24 | 22 | 22 |

## 4. Models Compared

- Variety only: prediction using fruit variety information.
- Fruit-balanced: a variety-based baseline with fruit-level balancing.
- Combined: a model combining variety information and spectral features.

## 5. Model Performance

### Performance by fruit type

| Fruit | Model | Samples | RMSE | MAE | R2 |
| --- | --- | --- | --- | --- | --- |
| Guava | Variety only | 324 | 1.6 | 1.244 | 0.478 |
| Guava | Fruit-balanced | 324 | 1.596 | 1.241 | 0.48 |
| Guava | Combined | 324 | 1.573 | 1.226 | 0.495 |
| Mango | Variety only | 116 | 2.644 | 2.102 | 0.734 |
| Mango | Fruit-balanced | 116 | 2.648 | 2.106 | 0.734 |
| Mango | Combined | 116 | 2.518 | 1.997 | 0.759 |

### Overall performance

| Model | Samples | RMSE | MAE | R2 |
| --- | --- | --- | --- | --- |
| Variety only | 440 | 1.931 | 1.47 | 0.873 |
| Fruit-balanced | 440 | 1.93 | 1.469 | 0.873 |
| Combined | 440 | 1.869 | 1.429 | 0.881 |

Lower RMSE and MAE indicate smaller prediction errors.
Higher R² indicates that predictions explain more variation
in measured Brix values.

## 6. Diagnostic Analysis

The following plots were generated from held-out predictions:

- plots/actual_vs_predicted.png
- plots/residuals_vs_predicted.png
- plots/absolute_error_by_fruit.png

The actual-versus-predicted plots show that predictions are
compressed towards the middle of the observed Brix ranges.
This is particularly visible in guava, where predictions
form two concentrated bands.

Mango predictions follow the general increase in actual Brix,
although errors remain at both lower and higher values.

## 7. Discussion and Limitations

The combined model achieved the lowest RMSE for both fruit types.
The improvement over the variety-only baseline was relatively
small for guava and more noticeable for mango.

The dataset contains a limited number of physical fruits,
especially for mango and less common varieties. The sample-level
metrics also include multiple subsamples from some physical fruits.

The diagnostic plots indicate that the model does not capture
the full range of observed Brix values equally well. Further data
collection across more fruits and Brix ranges may help improve
generalisation.

## 8. Conclusion

This project developed a reproducible pipeline for processing
multispectral fruit readings and predicting Brix values.

Evaluation using fruit-grouped cross-validation showed that
combining variety information with spectral features improved
the reported prediction metrics compared with the variety-only
baseline. Further validation on additional physical fruits is
needed before practical deployment.
