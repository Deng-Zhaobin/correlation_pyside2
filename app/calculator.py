import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from scipy.stats import pearsonr

def get_data_from_csv(file_path):
    """
    Reads a CSV file and extracts data based on the number of columns.
    - 1 column: use the first column.
    - 2 columns: use the second column.
    - >2 columns: use columns from the second to the end.
    """
    df = pd.read_csv(file_path)
    if len(df.columns) == 1:
        return [df.iloc[:, 0].values]
    elif len(df.columns) == 2:
        return [df.iloc[:, 1].values]
    else:
        return [df.iloc[:, i].values for i in range(1, len(df.columns))]

def calculate_correlation(data1, data2, method):
    """
    Calculates correlation between two datasets using the specified method.
    """
    results = []
    num_series = min(len(data1), len(data2))

    for i in range(num_series):
        d1 = data1[i]
        d2 = data2[i]

        # Ensure data is 1D
        if d1.ndim > 1: d1 = d1.flatten()
        if d2.ndim > 1: d2 = d2.flatten()

        # Pad shorter array
        if len(d1) > len(d2):
            d2 = np.pad(d2, (0, len(d1) - len(d2)), 'constant')
        elif len(d2) > len(d1):
            d1 = np.pad(d1, (0, len(d2) - len(d1)), 'constant')

        # Reshape for sklearn functions
        d1_reshaped = d1.reshape(1, -1)
        d2_reshaped = d2.reshape(1, -1)

        result = 0
        if method == 'Cosine Similarity':
            result = cosine_similarity(d1_reshaped, d2_reshaped)[0][0]
        elif method == 'Pearson Correlation':
            corr, _ = pearsonr(d1, d2)
            result = corr if not np.isnan(corr) else 0
        elif method == 'Spectral Angle Mapping':
            # SAM is 1 - cosine similarity, but often expressed in degrees
            cos_sim = cosine_similarity(d1_reshaped, d2_reshaped)[0][0]
            # Clamp the value to avoid domain errors with acos
            cos_sim = np.clip(cos_sim, -1.0, 1.0)
            result = np.arccos(cos_sim) * 180 / np.pi # in degrees

        results.append(result)

    return results
