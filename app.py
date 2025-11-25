from flask import Flask, jsonify, render_template
import random

app = Flask(__name__)

def generate_puzzle():
    a = random.randint(1, 20)
    b = random.randint(1, 20)
    op = random.choice(['+', '-', '*'])

    if op == '+':
        answer = a + b
    elif op == '-':
        answer = a - b
    else:
        answer = a * b

    # Generate incorrect options
    options = set()
    options.add(answer)
    while len(options) < 4:
        options.add(answer + random.randint(-10, 10))
    options = list(options)
    random.shuffle(options)

    return {
        'question': f"{a} {op} {b} = ?",
        'options': options,
        'answer': answer
    }

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_puzzle')
def get_puzzle():
    return jsonify(generate_puzzle())

if __name__ == '__main__':
    app.run(debug=True)                                                                                                                                   