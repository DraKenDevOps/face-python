from numpy import dot
from numpy.linalg import norm

def euclidean_distance(vec1, vec2, threshold=0.6):
    distance = norm(vec1 - vec2)
    if distance < threshold:
        print("Same person")
    else:
        print("Different person")
    return distance

def cosine_similarity(vec1, vec2, threshold=0.5):
    similar = dot(vec1, vec2) / (norm(vec1) * norm(vec2))
    if similar > threshold:
        print("Same person")
    else:
        print("Different person")
    return similar