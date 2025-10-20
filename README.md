# Network Attacks Detection with CNN and PCA (CICIDS2017)

This project applies Principal Component Analysis (PCA) for feature engineering and a Convolutional Neural Network (CNN) for intrusion detection using the CICIDS2017 dataset.  
All implementation was done in Python with PyTorch and Google Colab.

## Project Overview

- **Dataset:** The CICIDS2017 dataset ([original Kaggle link, now deprecated](https://www.kaggle.com/datasets/cicdataset/cicids2017/data); new sources may differ)
- **Methods:** PCA for dimensionality reduction; CNN model for classification
- **Result:** Achieved 98% accuracy on the validation set

## What is included in this repository

- `cnn_model.py`: PyTorch code for my CNN classifier (code is original or modified and commented by me)
- `figures/`: Screenshots with highlights from my data, plots, and results:
    - `data_sample.png`: Sample from original dataset
    - `feature_importance.png`: Feature importance plot  
    - `training_loss.png`: CNN training loss curve  
    - `accuracy_plot.png`: CNN training/validation accuracy curve  

_No raw data or full notebooks are included due to dataset unavailability and possible licensing._

## Key Steps & Highlights

1. **Data Exploration:**  
    ![Data Sample]

2. **Feature Engineering (PCA):**  
    ![Feature Importance](figures/feature_importance.png)

3. **CNN Training Performance:**  
    ![Training Loss](figures/training_loss.png)  
    ![Accuracy Plot](figures/accuracy_plot.png)

4. **Model Architecture & Predictions:**  

    # from model.summary()

 Model: "sequential"
_________________________________________________________________
 Layer (type)                Output Shape              Param #   
=================================================================
 conv1d (Conv1D)             (None, 76, 32)            128       
                                                                 
 max_pooling1d (MaxPooling1  (None, 38, 32)            0         
 D)                                                              
                                                                 
 conv1d_1 (Conv1D)           (None, 36, 64)            6208      
                                                                 
 max_pooling1d_1 (MaxPoolin  (None, 18, 64)            0         
 g1D)                                                            
                                                                 
 flatten (Flatten)           (None, 1152)              0         
                                                                 
 dense (Dense)               (None, 32)                36896     
                                                                 
 dense_1 (Dense)             (None, 4)                 132       
                                                                 
=================================================================
Total params: 43364 (169.39 KB)
Trainable params: 43364 (169.39 KB)
Non-trainable params: 0 (0.00 Byte)


## Limitations & Data Availability

> **Note:**  
> The exact version of the dataset used in this project may no longer be available on Kaggle; newer CICIDS2017 uploads may differ due to varied formatting/cleanup.  
> Preprocessing (feature cleaning, PCA) code is not included, as some implementation details and resources are no longer accessible.  
> If you wish to reproduce these results, you may need to adapt the code to current publicly available datasets.

## Reference

- [CICIDS2017 Dataset Info (Kaggle, as of 2024)](https://www.kaggle.com/datasets/sampadab17/cicids2017)
- [Original (now offline) dataset: https://www.kaggle.com/datasets/cicdataset/cicids2017/data]
- CNN model code is based on PyTorch, written and modified by me.