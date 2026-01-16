from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

app = Flask(__name__)
CORS(app)

# ==========================
# TRAIN MODELS LOCALLY (no .pkl)
# ==========================

# 1) Load dataset created from Colab (student_data.csv in backend/)
df = pd.read_csv("student_data.csv")

# 2) Data preprocessing (same as CELL 6)
df_processed = df.copy()

label_encoder = LabelEncoder()
df_processed["subject_encoded"] = label_encoder.fit_transform(df_processed["subjects"])

# Features / targets for note prediction
X_note = df_processed[["subject_encoded", "hour_study"]]
y_note = df_processed["note_examen"]

# Features / targets for hours prediction
X_hours = df_processed[["subject_encoded", "note_examen"]]
y_hours = df_processed["hour_study"]

# Train/test split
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

# 3) Train models (same logic as CELL 7)

# Model 1: predict note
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
    if r2 > best_score_note:
        best_score_note = r2
        best_model_note = model

# Model 2: predict hours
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
    if r2 > best_score_hours:
        best_score_hours = r2
        best_model_hours = model

# Now we have:
# - best_model_note
# - best_model_hours
# - scaler_note
# - scaler_hours
# - label_encoder
# exactly comme dans Colab, mais en mémoire

# Expose the selected best models under the names used in the prediction
# handlers. The prediction endpoints expect `model_note` and `model_hours`.
model_note = best_model_note
model_hours = best_model_hours

# Exercise Database
exercises_db = {
    "Framework et techniques Big Data": [
        {
            "id": 1,
            "title": "Introduction to Hadoop MapReduce",
            "difficulty": "Easy",
            "description": "Implement a word count program using Hadoop MapReduce framework.",
            "objectives": ["Understand MapReduce paradigm", "Write Mapper and Reducer classes", "Execute job on HDFS"],
            "duration": "2 hours"
        },
        {
            "id": 2,
            "title": "Apache Spark RDD Operations",
            "difficulty": "Medium",
            "description": "Perform data transformations and actions using Spark RDDs.",
            "objectives": ["Create RDDs from different sources", "Apply transformations", "Understand lazy evaluation"],
            "duration": "3 hours"
        },
        {
            "id": 3,
            "title": "Real-time Data Processing with Kafka",
            "difficulty": "Hard",
            "description": "Build a real-time data pipeline using Apache Kafka and Spark Streaming.",
            "objectives": ["Set up Kafka cluster", "Create producers and consumers", "Integrate with Spark Streaming"],
            "duration": "4 hours"
        }
    ],
    "Virtualisation et Cloud": [
        {
            "id": 1,
            "title": "Docker Container Basics",
            "difficulty": "Easy",
            "description": "Create and manage Docker containers for a web application.",
            "objectives": ["Write Dockerfile", "Build and run containers", "Manage container lifecycle"],
            "duration": "2 hours"
        },
        {
            "id": 2,
            "title": "Kubernetes Deployment",
            "difficulty": "Medium",
            "description": "Deploy a microservices application on Kubernetes cluster.",
            "objectives": ["Create deployment manifests", "Configure services and ingress", "Scale applications"],
            "duration": "3 hours"
        },
        {
            "id": 3,
            "title": "AWS Cloud Infrastructure",
            "difficulty": "Hard",
            "description": "Design and implement a scalable cloud infrastructure on AWS.",
            "objectives": ["Set up VPC and subnets", "Configure EC2, RDS, and S3", "Implement auto-scaling"],
            "duration": "5 hours"
        }
    ],
    "Développement Mobile": [
        {
            "id": 1,
            "title": "Basic Android UI Components",
            "difficulty": "Easy",
            "description": "Create an Android app with various UI components and layouts.",
            "objectives": ["Use LinearLayout and ConstraintLayout", "Implement buttons and text fields", "Handle user interactions"],
            "duration": "2 hours"
        },
        {
            "id": 2,
            "title": "REST API Integration",
            "difficulty": "Medium",
            "description": "Build a mobile app that consumes RESTful APIs using Retrofit.",
            "objectives": ["Configure Retrofit client", "Parse JSON responses", "Display data in RecyclerView"],
            "duration": "3 hours"
        },
        {
            "id": 3,
            "title": "Local Database with Room",
            "difficulty": "Hard",
            "description": "Implement offline-first mobile app with Room database and sync.",
            "objectives": ["Design database schema", "Implement DAO operations", "Sync with remote server"],
            "duration": "4 hours"
        }
    ],
    "Développement des applications réparties": [
        {
            "id": 1,
            "title": "Socket Programming Basics",
            "difficulty": "Easy",
            "description": "Create a simple client-server application using TCP sockets.",
            "objectives": ["Implement server socket", "Create client connection", "Exchange messages"],
            "duration": "2 hours"
        },
        {
            "id": 2,
            "title": "RMI Application Development",
            "difficulty": "Medium",
            "description": "Build a distributed application using Java RMI technology.",
            "objectives": ["Define remote interfaces", "Implement remote objects", "Set up RMI registry"],
            "duration": "3 hours"
        },
        {
            "id": 3,
            "title": "Microservices with gRPC",
            "difficulty": "Hard",
            "description": "Develop a microservices architecture using gRPC for communication.",
            "objectives": ["Define Protocol Buffers", "Implement gRPC services", "Handle streaming"],
            "duration": "4 hours"
        }
    ],
    "Machine Learning": [
        {
            "id": 1,
            "title": "Linear Regression Implementation",
            "difficulty": "Easy",
            "description": "Implement linear regression from scratch and using scikit-learn.",
            "objectives": ["Understand gradient descent", "Calculate cost function", "Evaluate model performance"],
            "duration": "2 hours"
        },
        {
            "id": 2,
            "title": "Classification with Random Forest",
            "difficulty": "Medium",
            "description": "Build a classification model using Random Forest algorithm.",
            "objectives": ["Preprocess data", "Train and tune model", "Analyze feature importance"],
            "duration": "3 hours"
        },
        {
            "id": 3,
            "title": "Deep Learning with Neural Networks",
            "difficulty": "Hard",
            "description": "Create a neural network for image classification using TensorFlow.",
            "objectives": ["Design network architecture", "Implement training loop", "Apply regularization"],
            "duration": "5 hours"
        }
    ],
    "Sécurité informatique": [
        {
            "id": 1,
            "title": "Password Hashing and Salting",
            "difficulty": "Easy",
            "description": "Implement secure password storage using hashing algorithms.",
            "objectives": ["Understand hashing concepts", "Implement bcrypt", "Verify passwords securely"],
            "duration": "1.5 hours"
        },
        {
            "id": 2,
            "title": "SQL Injection Prevention",
            "difficulty": "Medium",
            "description": "Identify and prevent SQL injection vulnerabilities.",
            "objectives": ["Detect vulnerable code", "Use parameterized queries", "Implement input validation"],
            "duration": "2.5 hours"
        },
        {
            "id": 3,
            "title": "Penetration Testing Basics",
            "difficulty": "Hard",
            "description": "Perform basic penetration testing on a vulnerable web application.",
            "objectives": ["Use security tools", "Identify vulnerabilities", "Write security report"],
            "duration": "4 hours"
        }
    ],
    "Architecture SOA et services Web": [
        {
            "id": 1,
            "title": "RESTful API Design",
            "difficulty": "Easy",
            "description": "Design and implement a RESTful API following best practices.",
            "objectives": ["Define resource endpoints", "Implement CRUD operations", "Handle HTTP methods"],
            "duration": "2 hours"
        },
        {
            "id": 2,
            "title": "SOAP Web Services",
            "difficulty": "Medium",
            "description": "Create a SOAP web service with WSDL definition.",
            "objectives": ["Write WSDL file", "Implement service endpoint", "Generate client stubs"],
            "duration": "3 hours"
        },
        {
            "id": 3,
            "title": "API Gateway Implementation",
            "difficulty": "Hard",
            "description": "Set up an API gateway for microservices architecture.",
            "objectives": ["Configure routing", "Implement authentication", "Add rate limiting"],
            "duration": "4 hours"
        }
    ],
    "Anglais": [
        {
            "id": 1,
            "title": "Technical Writing Basics",
            "difficulty": "Easy",
            "description": "Write a technical documentation for a software project.",
            "objectives": ["Structure documentation", "Use clear language", "Include code examples"],
            "duration": "1.5 hours"
        },
        {
            "id": 2,
            "title": "Technical Presentation Skills",
            "difficulty": "Medium",
            "description": "Prepare and deliver a technical presentation in English.",
            "objectives": ["Create presentation slides", "Practice pronunciation", "Handle Q&A session"],
            "duration": "2 hours"
        },
        {
            "id": 3,
            "title": "Technical Interview Preparation",
            "difficulty": "Hard",
            "description": "Practice common technical interview questions and scenarios.",
            "objectives": ["Answer behavioral questions", "Explain technical concepts", "Discuss projects"],
            "duration": "3 hours"
        }
    ],
    "Entreprenariat": [
        {
            "id": 1,
            "title": "Business Model Canvas",
            "difficulty": "Easy",
            "description": "Create a business model canvas for a tech startup idea.",
            "objectives": ["Identify value proposition", "Define customer segments", "Plan revenue streams"],
            "duration": "1.5 hours"
        },
        {
            "id": 2,
            "title": "Pitch Deck Creation",
            "difficulty": "Medium",
            "description": "Develop a compelling pitch deck for investors.",
            "objectives": ["Structure pitch content", "Design visual slides", "Practice pitch delivery"],
            "duration": "2.5 hours"
        },
        {
            "id": 3,
            "title": "Financial Projections",
            "difficulty": "Hard",
            "description": "Create financial projections and funding requirements.",
            "objectives": ["Estimate costs and revenues", "Calculate break-even", "Prepare funding strategy"],
            "duration": "3 hours"
        }
    ],
    "Préparation à l environement professionnel": [
        {
            "id": 1,
            "title": "CV and Resume Writing",
            "difficulty": "Easy",
            "description": "Create a professional CV tailored for IT positions.",
            "objectives": ["Structure CV properly", "Highlight technical skills", "Customize for jobs"],
            "duration": "1.5 hours"
        },
        {
            "id": 2,
            "title": "LinkedIn Profile Optimization",
            "difficulty": "Medium",
            "description": "Optimize LinkedIn profile for maximum professional visibility.",
            "objectives": ["Write compelling headline", "Showcase projects", "Build network"],
            "duration": "2 hours"
        },
        {
            "id": 3,
            "title": "Mock Interview Session",
            "difficulty": "Hard",
            "description": "Participate in a simulated job interview with feedback.",
            "objectives": ["Practice common questions", "Demonstrate soft skills", "Handle stress"],
            "duration": "2 hours"
        }
    ],
    "cross plateforme ionic vue js": [
        {
            "id": 1,
            "title": "Ionic Vue Setup and Components",
            "difficulty": "Easy",
            "description": "Set up an Ionic Vue project and create basic components.",
            "objectives": ["Initialize Ionic project", "Use Ionic components", "Navigate between pages"],
            "duration": "2 hours"
        },
        {
            "id": 2,
            "title": "Native Device Features",
            "difficulty": "Medium",
            "description": "Access native device features using Capacitor plugins.",
            "objectives": ["Use Camera plugin", "Implement Geolocation", "Store data locally"],
            "duration": "3 hours"
        },
        {
            "id": 3,
            "title": "Build and Deploy Mobile App",
            "difficulty": "Hard",
            "description": "Build and deploy Ionic Vue app to Android and iOS.",
            "objectives": ["Configure build settings", "Generate signed APK", "Prepare for stores"],
            "duration": "4 hours"
        }
    ],
    "framework javascript vue.js": [
        {
            "id": 1,
            "title": "Vue.js Fundamentals",
            "difficulty": "Easy",
            "description": "Create a Vue.js application with components and reactivity.",
            "objectives": ["Understand Vue instance", "Create components", "Use data binding"],
            "duration": "2 hours"
        },
        {
            "id": 2,
            "title": "Vuex State Management",
            "difficulty": "Medium",
            "description": "Implement state management using Vuex in a Vue.js application.",
            "objectives": ["Set up Vuex store", "Create mutations and actions", "Use getters"],
            "duration": "3 hours"
        },
        {
            "id": 3,
            "title": "Vue.js Full Stack Application",
            "difficulty": "Hard",
            "description": "Build a complete full-stack application with Vue.js frontend.",
            "objectives": ["Integrate with REST API", "Implement authentication", "Deploy application"],
            "duration": "5 hours"
        }
    ]
}

# Get all subjects
subjects_list = list(exercises_db.keys())


@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "message": "Student Performance Prediction API",
        "version": "1.0",
        "endpoints": [
            "/api/subjects",
            "/api/predict-note",
            "/api/predict-hours",
            "/api/exercises/<subject>"
        ]
    })


@app.route('/api/subjects', methods=['GET'])
def get_subjects():
    """Get all available subjects"""
    return jsonify({
        "success": True,
        "subjects": subjects_list
    })


@app.route('/api/predict-note', methods=['POST'])
def predict_note():
    """Predict exam note based on subject and study hours"""
    try:
        data = request.get_json()
        subject = data.get('subject')
        hours = float(data.get('hours'))

        # Validate inputs
        if subject not in subjects_list:
            return jsonify({"success": False, "error": "Subject not found"}), 400

        if hours < 3 or hours > 20:
            return jsonify({"success": False, "error": "Hours must be between 3 and 20"}), 400

        # Encode subject
        subject_encoded = label_encoder.transform([subject])[0]

        # Prepare input and predict
        X_input = np.array([[subject_encoded, hours]])
        X_input_scaled = scaler_note.transform(X_input)
        predicted_note = model_note.predict(X_input_scaled)[0]

        # Ensure note is within valid range
        predicted_note = max(0, min(20, predicted_note))

        # Determine performance level
        if predicted_note >= 16:
            performance = "Excellent"
            performance_icon = "stars"
            color = "#4CAF50"
            recommendation = "Keep up the great work!"
        elif predicted_note >= 14:
            performance = "Good"
            performance_icon = "thumb_up"
            color = "#8BC34A"
            recommendation = "You're doing well, aim for excellence!"
        elif predicted_note >= 12:
            performance = "Average"
            performance_icon = "menu_book"
            color = "#FF9800"
            recommendation = "Consider increasing study hours."
        elif predicted_note >= 10:
            performance = "Pass"
            performance_icon = "warning"
            color = "#FFC107"
            recommendation = "More study time recommended."
        else:
            performance = "Below Average"
            performance_icon = "error"
            color = "#F44336"
            recommendation = "Significant increase in study hours needed."

        return jsonify({
            "success": True,
            "data": {
                "subject": subject,
                "study_hours": hours,
                "predicted_note": round(predicted_note, 2),
                "performance": performance,
                "performance_icon": performance_icon,
                "color": color,
                "recommendation": recommendation
            }
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/predict-hours', methods=['POST'])
def predict_hours():
    """Predict required study hours based on subject and target note"""
    try:
        data = request.get_json()
        subject = data.get('subject')
        target_note = float(data.get('target_note'))

        # Validate inputs
        if subject not in subjects_list:
            return jsonify({"success": False, "error": "Subject not found"}), 400

        if target_note < 0 or target_note > 20:
            return jsonify({"success": False, "error": "Note must be between 0 and 20"}), 400

        # Encode subject
        subject_encoded = label_encoder.transform([subject])[0]

        # Prepare input and predict
        X_input = np.array([[subject_encoded, target_note]])
        X_input_scaled = scaler_hours.transform(X_input)
        predicted_hours = model_hours.predict(X_input_scaled)[0]

        # Ensure hours is within valid range
        predicted_hours = max(3, min(20, predicted_hours))

        # Select appropriate exercise
        exercises = exercises_db.get(subject, [])

        if target_note >= 16:
            difficulty = "Hard"
            study_tip = "Focus on advanced concepts and challenging problems."
        elif target_note >= 12:
            difficulty = "Medium"
            study_tip = "Practice intermediate level exercises regularly."
        else:
            difficulty = "Easy"
            study_tip = "Start with fundamentals and build a strong foundation."

        selected_exercise = next(
            (ex for ex in exercises if ex['difficulty'] == difficulty),
            exercises[0] if exercises else None
        )

        return jsonify({
            "success": True,
            "data": {
                "subject": subject,
                "target_note": target_note,
                "predicted_hours": round(predicted_hours, 1),
                "study_tip": study_tip,
                "recommended_exercise": selected_exercise,
                "all_exercises": exercises
            }
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/exercises/<subject>', methods=['GET'])
def get_exercises(subject):
    """Get exercises for a specific subject"""
    try:
        if subject not in exercises_db:
            return jsonify({"success": False, "error": "Subject not found"}), 404

        return jsonify({
            "success": True,
            "subject": subject,
            "exercises": exercises_db[subject]
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)