import numpy as np
import faiss

def cosine_similarity(vec1, vec2):
    faiss.normalize_L2(vec1)
    faiss.normalize_L2(vec2)
    return np.dot(vec1, vec2.T).squeeze()