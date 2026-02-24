# 🍷 Wine Quality Prediction – ML Web App

> A production-ready Machine Learning web application that predicts wine quality using a Random Forest Classifier, deployed on AWS EC2 with Gunicorn.

---

## 🚀 Live Application

🌐 **Live URL:** http://13.126.132.138:5000  

---

## 📌 Project Overview

This project predicts whether a wine sample is **Good** or **Bad** based on its physicochemical properties.

It demonstrates a complete **end-to-end Machine Learning workflow**, from model training to cloud deployment.

The application integrates:
- Machine Learning (Scikit-learn)
- Web Development (Flask)
- Production Deployment (Gunicorn)
- Cloud Hosting (AWS EC2)

---

## 🧠 Machine Learning Workflow

1. Data Preprocessing  
2. Feature Selection  
3. Model Training (Random Forest Classifier)  
4. Model Evaluation  
5. Model Serialization using Pickle  
6. Flask Integration  
7. Production Deployment with Gunicorn  

---

## 🤖 Model Details

**Algorithm Used:** Random Forest Classifier  

### Why Random Forest?

- Ensemble-based learning (multiple decision trees)
- Reduces overfitting
- Handles non-linear data effectively
- Performs well on structured tabular datasets

---

## 📊 Input Features

The model uses the following features:

- Fixed Acidity  
- Volatile Acidity  
- Citric Acid  
- Residual Sugar  
- Chlorides  
- Free Sulfur Dioxide  
- Total Sulfur Dioxide  
- Density  
- pH  
- Sulphates  
- Alcohol  

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Programming | Python |
| ML Library | Scikit-learn |
| Data Handling | Pandas, NumPy |
| Backend | Flask |
| Production Server | Gunicorn |
| Deployment | AWS EC2 |
| Model Storage | Pickle |
| Frontend | HTML, CSS |

---

## 📁 Project Structure

```
Wine-Quality-Prediction/
│
├── app.py
├── model.pkl
├── requirements.txt
├── templates/
│     └── index.html
├── static/
├── README.md
└── .gitignore
```

---

## ⚙️ How to Run Locally

1️⃣ Clone the repository

```
git clone https://github.com/Ambarish786/Wine-Quality-Prediction.git
```

2️⃣ Navigate into the project

```
cd Wine-Quality-Prediction
```

3️⃣ Install dependencies

```
pip install -r requirements.txt
```

4️⃣ Run the application

```
python app.py
```

5️⃣ Open in browser

```
http://127.0.0.1:5000
```

---

## 🌐 Production Deployment

The application is deployed on **AWS EC2** and served using **Gunicorn**:

```
gunicorn app:app --bind 0.0.0.0:5000
```

Security groups were configured to allow inbound traffic on port 5000.

---

## 💡 Key Learning Outcomes

- End-to-end ML system design  
- Real-world deployment challenges  
- Cloud networking configuration  
- Production WSGI server setup  
- Debugging host binding issues  

---

## 🔮 Future Improvements

- Add Nginx reverse proxy  
- Configure HTTPS with SSL  
- Containerize using Docker  
- Add database integration  
- Improve UI/UX  

---

## 👨‍💻 Author

**Ambarish CH**  
Aspiring Machine Learning Engineer 🚀  

---

⭐ If you found this project interesting, feel free to star the repository!