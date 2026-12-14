import numpy as np

from math_lab.core.validation import array


def vector_operations(a, b):
    a, b = array(a), array(b)
    if a.shape != b.shape:
        raise ValueError("Vector dimensions must match")
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na == 0 or nb == 0:
        raise ValueError("Cosine similarity is undefined for a zero vector")
    return {"sum": a + b, "dot": float(a @ b), "cosine": float((a @ b) / (na * nb))}


def transform(matrix, vector):
    m, v = array(matrix, 2), array(vector)
    if m.shape[1] != v.size:
        raise ValueError("Incompatible matrix and vector dimensions")
    return m @ v


def eigenvectors(matrix):
    m = array(matrix, 2)
    if m.shape[0] != m.shape[1]:
        raise ValueError("Matrix must be square")
    return np.linalg.eig(m)
