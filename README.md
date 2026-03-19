# Fruit-Quality-Classification-System-using-Machine-Learning



# 🍎 Fruit Quality & Classification System using Machine Learning

## 📌 Project Overview

This project is a **Machine Learning-based web application** that can automatically identify:

* ✅ Fruit Name (Apple, Banana, Orange, etc.)
* ✅ Fruit Quality (Fresh / Rotten)
* ✅ Freshness Percentage
* ✅ Eatability Status (Eatable / Not Eatable)

The system uses a **Convolutional Neural Network (CNN)** model to analyze fruit images and provide real-time predictions.

---

## 🎯 Objectives

* Detect different types of fruits
* Classify fruit quality (Fresh vs Rotten)
* Calculate freshness percentage
* Determine whether the fruit is safe to eat
* Build a simple web interface for user interaction

---

## 🧠 Technologies Used

* **Python 3.x**
* **TensorFlow / Keras** (Deep Learning)
* **OpenCV** (Image Processing)
* **NumPy**
* **Flask** (Web Framework)
* **HTML, CSS** (Frontend)

---

## 📂 Project Structure

```bash
fruit_quality_project/
│
├── dataset/
│     ├── FreshApple/
│     ├── RottenApple/
│     ├── FreshBanana/
│     ├── RottenBanana/
│     ├── FreshOrange/
│     ├── RottenOrange/
│
├── static/
├── templates/
│     ├── index.html
│     ├── result.html
│
├── app.py
├── train_model.py
├── fruit_quality_model.h5
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

The dataset contains images of fruits categorized into:

* Fresh Apple / Rotten Apple
* Fresh Banana / Rotten Banana
* Fresh Orange / Rotten Orange

Dataset source: Kaggle (Fruits Fresh and Rotten Dataset)

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/fruit-quality-project.git
cd fruit-quality-project
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🧪 Model Training

Run the following command to train the model:

```bash
python train_model.py
```

This will generate:

```bash
fruit_quality_model.h5
```

---

## 🚀 Run the Application

Start the Flask server:

```bash
python app.py
```

Open browser:

```bash
http://127.0.0.1:5000
```

---

## 🧠 How It Works

1. User uploads a fruit image
2. Image is preprocessed (resize, normalize)
3. CNN model predicts the class
4. Output is interpreted as:

   * Fruit Name
   * Quality (Fresh/Rotten)
   * Freshness %
   * Eatability

---

## 📈 Output Example

```
Fruit Name: Apple  
Quality: Fresh  
Freshness: 92.34%  
Eatability: Eatable  
```

---

## 🧮 Freshness Logic

| Percentage | Condition          |
| ---------- | ------------------ |
| 0–30%      | Not Eatable        |
| 31–50%     | Not Recommended    |
| 51–70%     | Eatable (Use Soon) |
| 71–100%    | Fresh & Eatable    |

---

## 🔮 Future Enhancements

* Add more fruit categories 🍇🍉🍍
* Improve model accuracy
* Deploy on cloud (Render / Heroku)
* Mobile app integration 📱
* Real-time camera detection

---

## 🙌 Conclusion

This project demonstrates how **Machine Learning and Web Development** can be combined to solve real-world problems like food quality detection.

---


