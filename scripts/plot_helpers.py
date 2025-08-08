import matplotlib.pyplot as plt

def plot_ndvi_map(ndvi_array, title="NDVI Map"):
    plt.figure(figsize=(7, 7))
    plt.imshow(ndvi_array, cmap='RdYlGn', vmin=-1, vmax=1)
    plt.colorbar(label="NDVI value")
    plt.title(title)
    plt.axis('off')
    plt.show()