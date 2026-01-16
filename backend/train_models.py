# train_models.py
# Script local pour entraîner les modèles et créer les fichiers .pkl dans backend/models

import os
import warnings

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib

warnings.filterwarnings("ignore")


def main():
    
    # ============================================================
    # 1) Dataset (copier/coller ton bloc data = """ ... """)
    # ============================================================
    data = """id_student,subjects,hour_study,note_examen
1,Framework et techniques Big Data,15,14
2,Virtualisation et Cloud,12,12
3,Développement Mobile,18,16
4,Développement des applications réparties,10,11
5,Machine Learning,20,17
6,Sécurité informatique,14,13
7,Architecture SOA et services Web,8,9
8,Anglais,11,12
9,Entreprenariat,6,8
10,Préparation à l environement professionnel,9,10
11,cross plateforme ionic vue js,16,14
12,framework javascript vue.js,19,18
13,Framework et techniques Big Data,7,7
14,Virtualisation et Cloud,13,12
15,Développement Mobile,20,19
16,Développement des applications réparties,11,10
17,Machine Learning,18,17
18,Sécurité informatique,4,5
19,Architecture SOA et services Web,14,13
20,Anglais,17,16
21,Entreprenariat,10,11
22,Préparation à l environement professionnel,5,6
23,cross plateforme ionic vue js,19,17
24,framework javascript vue.js,12,13
25,Framework et techniques Big Data,20,18
26,Virtualisation et Cloud,8,9
27,Développement Mobile,15,14
28,Développement des applications réparties,18,17
29,Machine Learning,6,6
30,Sécurité informatique,17,15
31,Architecture SOA et services Web,13,12
32,Anglais,9,10
33,Entreprenariat,14,13
34,Préparation à l environement professionnel,3,4
35,cross plateforme ionic vue js,11,11
36,framework javascript vue.js,20,19
37,Framework et techniques Big Data,10,10
38,Virtualisation et Cloud,16,15
39,Développement Mobile,13,13
40,Développement des applications réparties,7,7
41,Machine Learning,19,18
42,Sécurité informatique,15,14
43,Architecture SOA et services Web,8,8
44,Anglais,12,12
45,Entreprenariat,18,16
46,Préparation à l environement professionnel,11,11
47,cross plateforme ionic vue js,20,18
48,framework javascript vue.js,9,9
49,Framework et techniques Big Data,17,16
50,Virtualisation et Cloud,5,5
51,Développement Mobile,14,13
52,Développement des applications réparties,16,15
53,Machine Learning,12,12
54,Sécurité informatique,20,19
55,Architecture SOA et services Web,18,17
56,Anglais,4,5
57,Entreprenariat,15,14
58,Préparation à l environement professionnel,13,12
59,cross plateforme ionic vue js,7,7
60,framework javascript vue.js,19,18
61,Framework et techniques Big Data,16,15
62,Virtualisation et Cloud,20,19
63,Développement Mobile,8,8
64,Développement des applications réparties,17,16
65,Machine Learning,11,11
66,Sécurité informatique,10,10
67,Architecture SOA et services Web,20,18
68,Anglais,18,17
69,Entreprenariat,3,3
70,Préparation à l environement professionnel,14,13
71,cross plateforme ionic vue js,12,12
72,framework javascript vue.js,6,6
73,Framework et techniques Big Data,19,18
74,Virtualisation et Cloud,17,16
75,Développement Mobile,11,10
76,Développement des applications réparties,20,19
77,Machine Learning,13,13
78,Sécurité informatique,9,9
79,Architecture SOA et services Web,18,17
80,Anglais,15,14
81,Entreprenariat,20,18
82,Préparation à l environement professionnel,10,10
83,cross plateforme ionic vue js,5,5
84,framework javascript vue.js,16,15
85,Framework et techniques Big Data,12,12
86,Virtualisation et Cloud,19,18
87,Développement Mobile,7,7
88,Développement des applications réparties,18,17
89,Machine Learning,20,20
90,Sécurité informatique,14,13
91,Architecture SOA et services Web,6,6
92,Anglais,19,18
93,Entreprenariat,13,12
94,Préparation à l environement professionnel,17,16
95,cross plateforme ionic vue js,20,19
96,framework javascript vue.js,8,8
97,Framework et techniques Big Data,18,17
98,Virtualisation et Cloud,11,11
99,Développement Mobile,5,5
100,framework javascript vue.js,20,19
...
499,Développement Mobile,11,11
500,framework javascript vue.js,16,15"""

    # (⚠️ remarque : dans le message précédent tu as TOUT ce bloc.
    #  Ici, remplace les "..." par le reste de tes lignes jusqu'à 500.)

    # Créer DataFrame
    from io import StringIO
    df = pd.read_csv(StringIO(data))

# ⚠️ ENLEVER toutes les lignes qui contiennent des NaN
df = df.dropna().reset_index(drop=True)

# ============================================================
# 2) Préprocessing (comme dans ton Colab)
# ============================================================
df_processed = df.copy()

    label_encoder = LabelEncoder()
    df_processed["subject_encoded"] = label_encoder.fit_transform(df_processed["subjects"])

    # Features / targets
    X_note = df_processed[["subject_encoded", "hour_study"]]
    y_note = df_processed["note_examen"]

    X_hours = df_processed[["subject_encoded", "note_examen"]]
    y_hours = df_processed["hour_study"]

    # Split
    X_train_note, X_test_note, y_train_note, y_test_note = train_test_split(
        X_note, y_note, test_size=0.2, random_state=42
    )

    X_train_hours, X_test_hours, y_train_hours, y_test_hours = train_test_split(
        X_hours, y_hours, test_size=0.2, random_state=42
    )

    # Scaling
    scaler_note = StandardScaler()
    X_train_note_scaled = scaler_note.fit_transform(X_train_note)
    X_test_note_scaled = scaler_note.transform(X_test_note)

    scaler_hours = StandardScaler()
    X_train_hours_scaled = scaler_hours.fit_transform(X_train_hours)
    X_test_hours_scaled = scaler_hours.transform(X_test_hours)

    # ============================================================
    # 3) Entraînement modèles (même logique que Colab)
    # ============================================================
    models_note = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
        "Gradient Boosting": GradientBoostingRegressor(n_estimators=100, random_state=42),
    }

    best_model_note = None
    best_score_note = -float("inf")

    for name, model in models_note.items():
        model.fit(X_train_note_scaled, y_train_note)
        y_pred = model.predict(X_test_note_scaled)

        r2 = r2_score(y_test_note, y_pred)
        print(f"[NOTE] {name} -> R² = {r2:.4f}")

        if r2 > best_score_note:
            best_score_note = r2
            best_model_note = model

    print(f"✅ Best model for note prediction R² = {best_score_note:.4f}")

    models_hours = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
        "Gradient Boosting": GradientBoostingRegressor(n_estimators=100, random_state=42),
    }

    best_model_hours = None
    best_score_hours = -float("inf")

    for name, model in models_hours.items():
        model.fit(X_train_hours_scaled, y_train_hours)
        y_pred = model.predict(X_test_hours_scaled)

        r2 = r2_score(y_test_hours, y_pred)
        print(f"[HOURS] {name} -> R² = {r2:.4f}")

        if r2 > best_score_hours:
            best_score_hours = r2
            best_model_hours = model

    print(f"✅ Best model for hours prediction R² = {best_score_hours:.4f}")

    # ============================================================
    # 4) Sauvegarde des modèles en .pkl dans backend/models
    # ============================================================
    os.makedirs("models", exist_ok=True)

    joblib.dump(best_model_note,  "models/model_note_predection.pkl")
    joblib.dump(best_model_hours, "models/model_hours_predection.pkl")
    joblib.dump(scaler_note,      "models/scaler_note.pkl")
    joblib.dump(scaler_hours,     "models/scaler_hours.pkl")
    joblib.dump(label_encoder,    "models/label_encoder.pkl")

    print("\n✅ Modèles et preprocessors sauvegardés dans le dossier 'models/'")


if __name__ == "__main__":
    main()