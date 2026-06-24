# format: [fitur, label]
data = [
    [2, 0],
    [4, 0],
    [6, 0],
    [8, 1],
    [10, 1],
    [11, 1]
]

def gini(data):
    total = len(data)
    if not data:
        return 0
    count_0 = 0
    count_1 = 0
    
    for row in data:
        if row[1] == 0:
            count_0 += 1
        else:
            count_1 += 1
    p0 = count_0 / total
    p1 = count_1 / total
    
    return 1 - (p0**2 + p1**2)
def split(data, threshold):
    kiri = []
    kanan = []
    
    for row in data:
        if row[0] <= threshold:
            kiri.append(row)
        else:
            kanan.append(row)
    return kiri,kanan

def best_split(data):
    best_gini = 999
    best_threshold = None
    for row in data:
        threshold = row[0]
        kiri, kanan = split(data, threshold)
        if len(kiri) == 0 or len(kanan) == 0:
            continue
        gini_kiri = gini(kiri)
        gini_kanan = gini(kanan)
        
        total = len(data)
        gini_total = (len(kiri)/total)*gini_kiri + (len(kanan)/total)*gini_kanan
        
        if gini_total < best_gini:
            best_gini = gini_total
            best_threshold = threshold
    return best_threshold

def majority(data):
    count_0 = 0
    count_1 = 0
    for row in data:
        if row[1] == 0:
            count_0 += 1
        else:
            count_1 += 1
    if count_1 > count_0:
        return 1
    return 0

def build_tree(data, depth=0, max_depth=3):
    if len(data) == 0:
        return None
    labels = [row[1] for row in data]
    
    if labels.count(labels[0]) == len(data):
        return labels[0]
    if depth >= max_depth:
        return majority(data)
    
    threshold = best_split(data)
    kiri, kanan = split(data, threshold)
    return {
        'threshold': threshold,
        'kiri': build_tree(kiri, depth+1, max_depth),
        'kanan': build_tree(kanan, depth+1, max_depth)
    }
def predict(tree, x):
    if type(tree) != dict:
        return tree
    if x <= tree['threshold']:
        return predict(tree['kiri'], x)
    else:
        return predict(tree['kanan'], x)

tree = build_tree(data)
print("Gini:",gini(data))
print("Split:",split(data,6))
print("Best split:",best_split(data))
print('Majority: ', majority(data))
print('Build Tree:', build_tree(data,0,3))
print('Tree :',tree)
print('Predict: ', predict(tree, 7))