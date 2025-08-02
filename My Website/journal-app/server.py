from flask import Flask, request, jsonify
import pickle
from flask_cors import CORS
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = Flask(__name__)
#CORS(app)
CORS(app, origins=["http://localhost:5500"])

ml_model = pickle.load(open('model1.pkl', 'rb'))
    
@app.route('/', methods=['GET'])
def home():
    data = {
        "message":"API is Running"
    }
    return jsonify(data)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        gender = request.form['gender']
        age = int(request.form['age'])
        academic_pressure = float(request.form['academicPressure'])
        study_satisfaction = float(request.form['studySatisfaction'])
        sleep_duration = float(request.form['sleepDuration'])
        suicidal_thoughts = request.form['suicidalThoughts']
        study_hours = int(request.form['studyHours'])
        financial_stress = int(request.form['financialStress'])
        family_history = request.form['familyHistory']
        if request.form['dietaryHabits'] == 'unhealthy':
            dietary_habits_mod = 0
            dietary_habits_unhealthy = 1
        else:
            dietary_habits_mod = 1
            dietary_habits_unhealthy = 0

        gender_map = {'male': 1, 'female': 0}
        binary_map = {'yes': 1, 'no': 0}

        gender_encoded = gender_map[gender]
        suicidal_encoded = binary_map[suicidal_thoughts]
        family_history_encoded = binary_map[family_history]

        
        input_data = [[
            gender_encoded,
            age,
            academic_pressure,
            study_satisfaction,
            sleep_duration,
            suicidal_encoded,
            study_hours,
            financial_stress,
            family_history_encoded,
            dietary_habits_mod,
            dietary_habits_unhealthy
        ]]

        
        prediction = ml_model.predict(input_data)[0]

        
        result_text = "Signs of Depression Detected" if prediction == 1 else "No Signs of Depression Detected"
        #print(f"Prediction result: {result_text}")
        return f"<h2>Prediction: {result_text}</h2>"
        #print(input_data)

    except Exception as e:
        return f"<h3>Error: {str(e)}</h3>"
        #print(input_data)
    
# input_data = [[1, 16, 5, 1, 4, 1, 1, 12, 5, 1, 0]]
# print(predict())


@app.route('/analyze_sentiment', methods=['POST'])
def analyze_sentiment():
    data = request.get_json()
    text = data.get('text')
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a sentiment analysis tool. Respond with a number from 1 to 5; 1: Depressed, 2: Not Happy, 3: Okayish, 4: Fine, 5: Very Happy"},
            {"role": "user", "content": text}
        ]
    )

    sentiment = response.choices[0].message.content.strip()
    
    return jsonify({"sentiment": sentiment})

if __name__ == '__main__':
    app.run(debug=True)
