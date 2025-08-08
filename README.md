## GIS NDVI Analysis
This project demonstrates a simple NDVI (Normalized Difference Vegetation Index) analysis using Jupyter Notebook.
We calculate and visualize NDVI from small simulated Red and NIR band data arrays.

## About the Data
The file `data/simulated_data.npy` contains a dictionary with two keys:
- `'red'`: Red band (2D numpy array)
- `'nir'`: Near-infrared band (2D numpy array)

You can update this file with your own data in the same format to rerun the analysis.

## NDVI Formula
The NDVI is calculated as:
```
NDVI = (NIR - Red) / (NIR + Red + ε)
```
Where ε is a small constant added to avoid division by zero.

## Output
The notebook will:
- Calculate NDVI using simulated data
- Plot and display NDVI map using matplotlib
- Show basic statistics like min, max, and mean NDVI values
- Perform a simple NDVI filter example

© mdkhademali