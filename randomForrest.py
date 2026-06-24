import random

def bootstrap_sampling(X, y):
    X_sample = []
    y_sample = []
    n = len(X)
    for i in range(n):
        i = random.randint(0,n-1)
        X_sample.append(X[i])
        y_sample.append(y[i])
    return X_sample, y_sample

def gini(y):
    total = len(y)
    if total == 0:
        return 0
    p0 = y.count(0) / total
    p1 = y.count(1) / total
    
    return 1 - (p0**2 + p1**2)

def random_feature(n_feature, k):
    fitur = list(range(n_feature))
    selected_feature = random.sample(fitur,k)
    return selected_feature

def best_split(X, y, selected_features):
    best_feature = None
    best_gini = 999
    best_threshold = None
    for feature in selected_features:
        values = sorted(set([x[feature] for x in X]))
        for i in range(len(values)-1):
            t = (values[i] + values[i+1]) / 2
            y_kiri = []
            y_kanan = []
            for j in range(len(X)):
                if X[j][feature] <= t:
                    y_kiri.append(y[j])
                else:
                    y_kanan.append(y[j])
            total = len(y)
            score = ((len(y_kiri)/total) * gini(y_kiri) + (len(y_kanan)/total) * gini(y_kanan))
            
            if score < best_gini:
                best_gini = score
                best_threshold = t
                best_feature = feature
            
    return best_feature,best_threshold
def train_tree(X, y):
    selected_features = random_feature(
        len(X[0]),
        k = 2
    )
    feature, threshold = best_split(X, y, selected_features)
    kiri = []
    kanan = []
    for i in range(len(X)):
        if X[i][feature] <= threshold:
            kiri.append(y[i])
        else:
            kanan.append(y[i])
    # Majority vote
    def majority(data):
        return 1 if data.count(1) > data.count(0) else 0

    return {
        'threshold': threshold,
        'kiri': majority(kiri),
        'kanan': majority(kanan),
        'feature': feature
    }

def random_forest(X,y,n_trees=5):
    forest = []
    for _ in range(n_trees):
        X_sample, y_sample = bootstrap_sampling(X, y)
        tree = train_tree(X_sample, y_sample)
        forest.append(tree)
    return forest
def predict_tree(tree, x):
    feature = tree['feature']
    if x[feature] <= tree['threshold']:
        return tree['kiri']
    else:
        return tree['kanan']
    
def predict_forest(forest, x):
    votes = []
    for tree in forest:
        pred = predict_tree(tree,x)
        votes.append(pred)
    return 1 if votes.count(1) > votes.count(0) else 0


X = [
    [90, 85, 80],
    [88, 82, 75],
    [60, 65, 70],
    [55, 50, 60],
    [95, 92, 90],
    [58, 55, 65]
]
y = [1, 1, 0, 0, 1, 0]

forest = random_forest(X,y,5)
print('bootstrap sampling: ', bootstrap_sampling(X, y))
print("Gini:",gini(y))
print("Best split:",best_split(X, y, [0,2]))


print('Prediksi:', predict_forest(forest, [91, 86, 82]))