X = [3,4,6,8,10,11]
y = [3.5, 4.2, 5.1, 6.8, 7.4,8.5]

def variance(y):
    mean = (sum(y)) / len(y)
    total = 0
    for nilai in y:
        total += (nilai - mean) **2
    
    return total / len(y) # -> Variance

def split(X, y,threshold):
    X_kiri = []
    X_kanan = []
    y_kiri = []
    y_kanan = []
    for i in range(len(X)):
        if X[i] <= threshold:
            X_kiri.append(X[i])
            y_kiri.append(y[i])
        else:
            X_kanan.append(X[i])
            y_kanan.append(y[i])
    return X_kiri,X_kanan,y_kiri,y_kanan
def best_split(X,y):
    best_variances = float("inf")
    best_threshold = None
    for i in range(len(X)):
        threshold = X[i]
        X_kiri, X_kanan, y_kiri, y_kanan = split(X,y,threshold)
        if len(y_kiri) == 0 or len(y_kanan) == 0:
            continue
        variance_kiri = variance(y_kiri)
        variance_kanan = variance(y_kanan)
        
        weight_variance = (len(y_kiri)/len(y))*variance_kiri + (len(y_kanan)/len(y))*variance_kanan
        
        if weight_variance < best_variances:
            best_threshold = threshold
            best_variances = weight_variance
    return best_threshold, best_variances
def build_tree(X,y, depth=0, max_depth=3):
    if len(set(y)) == 1:
        return sum(y) / len(y)
    threshold,variances = best_split(X,y)
    if threshold is None:
        return sum(y)/len(y)
    if depth >= max_depth:
        return sum(y) / len(y)
    X_kiri, X_kanan, y_kiri, y_kanan = split(X,y,threshold)
    return {
        "threshold": threshold,
        "kiri": build_tree(X_kiri,y_kiri, depth+1, max_depth),
        "kanan": build_tree(X_kanan,y_kanan, depth+1, max_depth)
    }
def predict(tree, x_baru):
    if not isinstance(tree, dict):
        return tree
    
    if x_baru <= tree["threshold"]:
        return predict(tree['kiri'], x_baru)
    else:
        return predict(tree['kanan'], x_baru)
    
tree = build_tree(X,y)
umur = int(input('Masukkan Umur: '))
hasil = predict(tree, umur)
print(f'Prediksi gaji umur {umur} adalah {hasil}')
print(sum(y) / len(y))
print(variance(y))