
import os
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from ai_engine.question_generator import QuestionGenerator
from ai_engine.answer_evaluator import evaluate_answer
from ai_engine.scoring import calculate_score
from ai_engine.feedback import generate_feedback
import secrets

app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(16))

QGEN = QuestionGenerator()
QUESTION_CATEGORIES = ['aptitude', 'hr', 'technical', 'coding']


def init_session():
    session.clear()
    session['score'] = 0
    session['round'] = 0
    session['history'] = []
    session['difficulty'] = 1
    session['category_index'] = 0
    session['category'] = QUESTION_CATEGORIES[0]
    session['asked_questions'] = []
    session['questions_asked'] = 0
    session['round_complete'] = False


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/start', methods=['POST'])
def start():
    data = request.json or {}
    mode = data.get('mode', 'cycle')  # 'cycle' or 'single'
    init_session()
    session['mode'] = mode
    if mode == 'single':
        session['category'] = data.get('category', 'technical')
        session['category_index'] = QUESTION_CATEGORIES.index(session['category']) if session['category'] in QUESTION_CATEGORIES else 0
    return jsonify({'status': 'ok', 'message': 'Interview started', 'category': session['category'], 'mode': mode})


@app.route('/api/question', methods=['GET'])
def get_question():
    mode = session.get('mode', 'cycle')
    if mode == 'cycle':
        # Cycle through categories: aptitude -> hr -> technical -> coding -> repeat
        idx = session.get('category_index', 0)
        session['category'] = QUESTION_CATEGORIES[idx % len(QUESTION_CATEGORIES)]
        session['category_index'] = (idx + 1) % len(QUESTION_CATEGORIES)
    
    category = session.get('category', 'technical')
    difficulty = session.get('difficulty', 1)
    exclude = session.get('asked_questions', [])
    q = QGEN.next_question(category=category, difficulty=difficulty, exclude_ids=exclude)
    session['active_question'] = q['id']
    asked = session.get('asked_questions', [])
    asked.append(q['id'])
    session['asked_questions'] = asked[-50:]
    return jsonify(q)


def get_round_summary():
    total = session.get('score', 0)
    rounds = session.get('round', 0)
    history = session.get('history', [])
    avg = total / max(1, rounds)
    return {'total_score': total, 'rounds': rounds, 'average': avg, 'history': history, 'questions_asked': session.get('questions_asked', 0)}


@app.route('/api/answer', methods=['POST'])
def submit_answer():
    data = request.json or {}
    answer = data.get('answer', '')
    qid = session.get('active_question')
    if qid is None:
        return jsonify({'error': 'No active question'}), 400

    q = QGEN.get_question_by_id(qid)
    eval_res = evaluate_answer(answer, q)
    score = calculate_score(eval_res)

    # update session
    session['round'] = session.get('round', 0) + 1
    session['questions_asked'] = session.get('questions_asked', 0) + 1
    session['score'] = session.get('score', 0) + score
    session['history'].append({'question': q, 'answer': answer, 'score': score, 'eval': eval_res})

    # adaptive difficulty: simple rule
    recent_avg = sum(h['score'] for h in session['history'][-3:]) / max(1, min(3, len(session['history'])))
    if recent_avg > 70:
        session['difficulty'] = min(5, session.get('difficulty', 1) + 1)
    elif recent_avg < 40:
        session['difficulty'] = max(1, session.get('difficulty', 1) - 1)

    feedback = generate_feedback(eval_res, q)
    # No round completion - infinite questions
    return jsonify({
        'score': score,
        'total_score': session['score'],
        'questions_asked': session['questions_asked'],
        'current_category': session.get('category', 'technical'),
        'eval': eval_res,
        'feedback': feedback
    })


@app.route('/api/summary', methods=['GET'])
def summary():
    total = session.get('score', 0)
    rounds = session.get('round', 0)
    history = session.get('history', [])
    avg = total / max(1, rounds)
    return jsonify({'total_score': total, 'rounds': rounds, 'average': avg, 'history': history})


@app.route('/api/restart', methods=['POST'])
def restart():
    init_session()
    return jsonify({'status': 'ok', 'message': 'Session reset'})


if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', '0').lower() in ('1', 'true', 'yes')
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
