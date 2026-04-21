import pickle
import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Load model and vectorizer
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

#  Route MUST be outside
@app.route('/')
def home():
    return render_template('index.html')


# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    news = data.get('news', '')

    if not news:
        return jsonify({'error': 'No input provided'})

    vec = vectorizer.transform([news])
    result = model.predict(vec)[0]
    prob = model.predict_proba(vec)[0]

    fake_prob = prob[0]
    real_prob = prob[1]

    if fake_prob > real_prob:
        output = "🚨 FAKE NEWS"
        confidence = round(fake_prob * 100, 2)
    else:
        output = "✅ REAL NEWS"
        confidence = round(real_prob * 100, 2)

    return jsonify({
        'result': output,
        'confidence': confidence,
        'fake_probability': round(fake_prob * 100, 2),
        'real_probability': round(real_prob * 100, 2)
    })


#  Required for Render
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)