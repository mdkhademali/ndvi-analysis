import numpy as np

def calculate_ndvi(red_band, nir_band):
    """Calculate NDVI from red and nir numpy arrays."""
    epsilon = 1e-10  # To avoid division by zero
    ndvi = (nir_band - red_band) / (nir_band + red_band + epsilon)
    return ndvi

def load_simulated_data(filepath):
    """Load sample data from a numpy .npy file."""
    return np.load(filepath, allow_pickle=True).item()  # expects a dict with 'red' and 'nir'