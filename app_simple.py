from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_cors import CORS
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)
CORS(app)

# Simple mock user for testing
mock_user = {'uid': 'test123', 'email': 'test@example.com', 'name': 'Test User'}

@app.route("/")
def index():
    return redirect(url_for('home'))

@app.route("/home")
def home():
    session['user'] = mock_user  # Auto-login for testing
    return render_template("home.html", user=session.get('user', {}))

@app.route("/login")
def login():
    session['user'] = mock_user  # Auto-login for testing
    return redirect(url_for('home'))

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route("/neurocheck")
def neurocheck():
    return render_template("neurocheck.html")

@app.route("/aboutus")
def aboutus():
    return render_template("aboutus.html")

@app.route('/scribble')
def scribble_scan():
    return render_template("handwritting.html")

@app.route('/gamified')
def gamified_learning():
    return render_template("gamified_learning.html")

@app.route('/soundquiz')
def sound_quiz():
    return render_template("sound_quiz_randomized.html")

@app.route('/vr')
def vr_scene():
    return render_template("vr.html")

@app.route('/comingsoon')
def coming_soon():
    return render_template("coming_soon.html")

@app.route('/progress')
def progress_dashboard():
    return render_template("progress_dashboard.html", 
                         time_tracking={}, scores={}, predictions=[], 
                         progress={}, progress_data={})

@app.route('/talktrace')
def talk_trace():
    return render_template("talk_trace.html")

@app.route('/reading_analyzer')
def pronunciation_feedback():
    return render_template("pronunciation_feedback.html")

@app.route('/experthelp')
def expert_help():
    return render_template("expert_help.html")

# Mock prediction endpoint
@app.route('/predict', methods=['POST'])
def predict():
    return jsonify({
        'prediction': 'Normal',
        'confidence': '85.2%'
    })

# Mock endpoints for AJAX calls
@app.route('/save_progress', methods=['POST'])
def save_progress():
    return jsonify({'status': 'success'})

@app.route('/log_result', methods=['POST'])
def log_result():
    return jsonify({'status': 'success'})

@app.route('/compare_text', methods=['POST'])
def compare_text():
    return jsonify({
        'accuracy': 85.5,
        'missing': [],
        'extra': [],
        'sentiment': 'positive'
    })

@app.route('/get_content')
def get_content():
    level = request.args.get('level', 'easy')
    sentences = {
        'easy': ['The sun is yellow', 'I see a red ball', 'Tom has a blue hat'],
        'medium': ['Reading books helps you learn new words', 'The boy is riding his bicycle'],
        'hard': ['Although she was nervous, Mia spoke clearly on stage']
    }
    import random
    sentence = random.choice(sentences.get(level, sentences['easy']))
    return jsonify({'sentence': sentence})

@app.route('/talktrace_predict', methods=['POST'])
def talktrace_predict():
    return jsonify({
        'prediction': 'Normal',
        'confidence': 85.2,
        'features': {
            'readability_score': 75.3,
            'grammar_errors': 1,
            'repetitions': 2,
            'filler_words': 3,
            'pronoun_I': 2,
            'pronoun_you': 1,
            'pronoun_they': 0
        }
    })

@app.route('/audio_upload', methods=['POST'])
def audio_upload():
    return jsonify({'status': 'success', 'message': 'Audio processed'})

@app.route('/reading_feedback', methods=['POST'])
def reading_feedback():
    return jsonify({
        'accuracy': 92.5,
        'wpm': 120,
        'missing': [],
        'extra': [],
        'sentiment': 'positive'
    })

@app.route('/auth', methods=['POST'])
def authenticate():
    return jsonify({'status': 'success'})

if __name__ == "__main__":
    print("Starting DYSLEXI application...")
    print("Open your browser and go to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)