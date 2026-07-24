from flask import Flask, render_template_string, request, session
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)


QUIZ = [
    {"q": "What is the correct way to create a list in Python?", "options": ["(1,2,3)", "[1,2,3]", "{1,2,3}"], "answer": 1},
    {"q": "Which keyword is used to define a function in Python?", "options": ["func", "def", "function"], "answer": 1},
    {"q": "What does 'len()' function return?", "options": ["Length of object", "Last element", "First element"], "answer": 0},
    {"q": "Which operator is used for exponentiation in Python?", "options": ["^", "**", "pow"], "answer": 1},
    {"q": "What is the output of: print(type([]))?", "options": ["<class 'list'>", "<class 'dict'>", "<class 'tuple'>"], "answer": 0}
]

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <style>
        body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); font-family: Arial; color: white; padding: 20px; }
        .container { max-width: 600px; margin: 0 auto; background: rgba(255,255,255,0.1); padding: 30px; border-radius: 15px; backdrop-filter: blur(10px); }
        h1 { text-align: center; color: #fff; text-shadow: 2px 2px 4px rgba(0,0,0,0.5); margin-bottom: 30px; }
        h3 { color: #ffeb3b; margin-bottom: 20px; }
        .option { background: rgba(255,255,255,0.2); margin: 10px 0; padding: 15px; border-radius: 10px; border: 2px solid transparent; transition: all 0.3s; }
        .option:hover { background: rgba(255,255,255,0.3); border-color: #ffeb3b; }
        input[type="radio"] { margin-right: 10px; }
        button { background: #ff6b6b; color: white; border: none; padding: 15px 30px; font-size: 16px; border-radius: 25px; cursor: pointer; margin-top: 20px; transition: all 0.3s; }
        button:hover { background: #ff5252; transform: translateY(-2px); }
        .score { text-align: center; font-size: 24px; color: #4caf50; margin: 20px 0; }
        a { color: #ffeb3b; text-decoration: none; font-weight: bold; }
        a:hover { color: #fff; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🐍 Python Quiz Challenge 🐍</h1>
        {% if current_q < total_q %}
            <form method="post">
                <h3>Question {{current_q+1}} of {{total_q}}: {{quiz[current_q].q}}</h3>
                {% for opt in quiz[current_q].options %}
                    <div class="option">
                        <input type="radio" name="answer" value="{{loop.index0}}" required> {{opt}}
                    </div>
                {% endfor %}
                <button type="submit">Next Question ➡️</button>
            </form>
        {% else %}
            <div class="score">
                <h2>🎉 Quiz Complete! 🎉</h2>
                <p>Your Score: {{score}}/{{total_q}}</p>
                {% if score == total_q %}
                    <p>🏆 Perfect Score! You're a Python Expert! 🏆</p>
                {% elif score >= total_q*0.8 %}
                    <p>🌟 Great job! You know Python well! 🌟</p>
                {% elif score >= total_q*0.6 %}
                    <p>👍 Good work! Keep practicing! 👍</p>
                {% else %}
                    <p>📚 Keep learning Python! You'll get better! 📚</p>
                {% endif %}
                <a href="/">🔄 Try Again</a>
            </div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def quiz():
    if 'current_q' not in session: session['current_q'] = session['score'] = 0
    if request.method == 'POST':
        if int(request.form['answer']) == QUIZ[session['current_q']]['answer']:
            session['score'] += 1
        session['current_q'] += 1
    return render_template_string(HTML, quiz=QUIZ, current_q=session['current_q'], 
                                score=session['score'], total_q=len(QUIZ))

if __name__ == '__main__': app.run(debug=True)