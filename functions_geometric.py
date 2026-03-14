def euclidean_distance(pos1, pos2):
    s=0.0
    for i in range(len(pos1)):
        s+=((pos1[i]-pos2[i])**2)
    return s**0.5