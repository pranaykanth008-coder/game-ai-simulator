import re


def _tokenize(text):
    return re.findall(r"\w+", text.lower())


def _answer_text(answer):
    return answer.lower()


def _match_keywords(answer_text, words, keywords):
    matched = []
    for k in keywords:
        key = k.lower()
        if key in answer_text:
            matched.append(k)
            continue
        compact_key = ''.join(key.split())
        compact_answer = ''.join(answer_text.split())
        if compact_key and compact_key in compact_answer:
            matched.append(k)
            continue
        if any(key in word or word in key for word in words):
            matched.append(k)
    return matched


def _code_style_bonus(answer_text):
    code_tokens = ['def ', 'return', 'console.log', 'print(', 'for ', 'while ', 'function ', '=>', 'lambda', '==', '!=', '[]=']
    return 0.1 if any(token in answer_text for token in code_tokens) else 0.0


def evaluate_answer(answer, question):
    """Return analysis dictionary with keyword matches, length, confidence hints, and simple sentiment."""
    answer_text = _answer_text(answer)
    tokens = _tokenize(answer)
    words = set(tokens)

    required = question.get('keywords', [])
    matched = _match_keywords(answer_text, words, required)

    # simple confidence detection
    confidence_words = {'confident', 'certain', 'sure', 'definitely', 'absolutely'}
    tentative_words = {'maybe', 'perhaps', 'might', 'could', 'unsure'}
    conf_score = 0
    if any(w in words for w in confidence_words):
        conf_score = 1.0
    elif any(w in words for w in tentative_words):
        conf_score = 0.3
    else:
        conf_score = 0.6

    # naive sentiment (positive/negative) by word lists
    positive = {'good', 'great', 'efficient', 'fast', 'reliable', 'successful'}
    negative = {'bad', 'slow', 'problem', 'fail', 'error'}
    pos = sum(1 for w in words if w in positive)
    neg = sum(1 for w in words if w in negative)
    sentiment = (pos - neg) / max(1, (pos + neg)) if (pos + neg) else 0

    length = len(tokens)
    code_bonus = _code_style_bonus(answer_text) if question.get('type') == 'code' else 0.0

    return {
        'matched_keywords': matched,
        'required_keywords': [k.lower() for k in required],
        'num_matched': len(matched),
        'length': length,
        'confidence_hint': conf_score,
        'sentiment': sentiment,
        'code_bonus': code_bonus,
    }
