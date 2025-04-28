import numpy as np
from sklearn.ensemble import RandomForestClassifier

def score(pred, true):
    return sum([1 if p == t else 0 for p,t in zip(pred, true)]) / len(pred)

with open('nonhate_training.txt' , 'r', encoding='utf-8') as f:
    nonhate_text = f.readlines()

with open('hate_training.txt' , 'r', encoding='utf-8') as f:
    hate_text = f.readlines()

with open('test.txt' , 'r', encoding='utf-8') as f:
    test_text = f.readlines()

with open('labels.txt' , 'r', encoding='utf-8') as f:
    labels_text = f.readlines()

model = RandomForestClassifier(n_estimators=100, random_state=20)

model.fit(nonhate_text, hate_text)

pred = model.predict(test_text)

print("Score: ", score(pred,labels_text)) #added for testing