from flask import Flask, render_template, request, redirect, url_for, session, Response
import sqlite3
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os
from werkzeug.utils import secure_filename
import cv2

app = Flask(__name__)
app.secret_key = "secretkey"
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load your trained model
model = load_model("fruit_quality_model.h5")
print("✅ Model loaded")

# Database setup
conn = sqlite3.connect('instance/users.db', check_same_thread=False)
c = conn.cursor()
c.execute('''
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    password TEXT
)
''')
conn.commit()

# ----------------- ROUTES -----------------
@app.route('/')
def home():
    return redirect('/login')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method=='POST':
        name=request.form['name']
        email=request.form['email']
        password=request.form['password']
        try:
            c.execute("INSERT INTO users (name,email,password) VALUES (?,?,?)",(name,email,password))
            conn.commit()
            return redirect('/login')
        except:
            return "User already exists!"
    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        email=request.form['email']
        password=request.form['password']
        c.execute("SELECT * FROM users WHERE email=? AND password=?",(email,password))
        user=c.fetchone()
        if user:
            session['user']=user[1]
            return redirect('/dashboard')
        else:
            return "Invalid credentials"
    return render_template('login.html')

@app.route('/dashboard', methods=['GET','POST'])
def dashboard():
    result=None
    filepath=None
    if request.method=='POST':
        if 'file' in request.files:
            file=request.files['file']
            if file.filename!='':
                filename=secure_filename(file.filename)
                filepath=os.path.join(UPLOAD_FOLDER, filename)
                file.save(filepath)

                # Correct preprocessing
                img=image.load_img(filepath,target_size=(128,128))
                img_array=image.img_to_array(img)/255.0
                img_array=np.expand_dims(img_array,axis=0)

                # Prediction
                pred=model.predict(img_array)[0][0]
                pred_percentage=round(pred*100,2)

                # Eatability
                if pred_percentage>70:
                    eatability="✅ Eatable"
                elif pred_percentage>=40:
                    eatability="⚠ Eat with caution"
                else:
                    eatability="❌ Not Eatable"

                result={
                    "percentage":pred_percentage,
                    "eatability":eatability
                }
    return render_template('dashboard.html',result=result,filepath=filepath,user=session.get('user'))

@app.route('/logout')
def logout():
    session.pop('user',None)
    return redirect('/login')

# ----------------- Video / Webcam -----------------
camera=cv2.VideoCapture(0)

def gen_frames():
    while True:
        success,frame=camera.read()
        if not success:
            break
        else:
            # Preprocess frame
            img=cv2.resize(frame,(128,128))
            img_array=img.astype('float32')/255.0
            img_array=np.expand_dims(img_array,axis=0)

            pred=model.predict(img_array)[0][0]
            pred_percentage=round(pred*100,2)
            if pred_percentage>70:
                eatability="✅ Eatable"
            elif pred_percentage>=40:
                eatability="⚠ Eat with caution"
            else:
                eatability="❌ Not Eatable"

            cv2.putText(frame,f"{pred_percentage}% {eatability}",(10,30),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

            ret,buffer=cv2.imencode('.jpg',frame)
            frame=buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n'+frame+b'\r\n')

@app.route('/video_feed')
def video_feed():
    return Response(gen_frames(),mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

