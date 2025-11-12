
# ai_grade.py - demonstração simples de treinar um classificador (TF-IDF + LogisticRegression)
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--train', required=True, help='CSV com colunas resposta,nota')
parser.add_argument('--predict', required=False, help='CSV com coluna resposta para predizer')
args = parser.parse_args()

df = pd.read_csv(args.train)
vect = TfidfVectorizer(max_features=2000)
X = vect.fit_transform(df['resposta'].astype(str))
y = df['nota'].astype(int)
model = LogisticRegression(max_iter=1000)
model.fit(X, y)
joblib.dump({'vect':vect, 'model':model}, 'ai_grade_model.pkl')
print("Modelo treinado e salvo em ai_grade_model.pkl")

if args.predict:
    df2 = pd.read_csv(args.predict)
    X2 = vect.transform(df2['resposta'].astype(str))
    preds = model.predict(X2)
    for r,p in zip(df2['resposta'], preds):
        print("Resposta:", r[:80].replace('\n',' '), "... => Nota prevista:", p)
