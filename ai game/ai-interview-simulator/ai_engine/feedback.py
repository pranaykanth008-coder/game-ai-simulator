def generate_feedback(eval_res, question):
    """Create human-friendly feedback from evaluation results."""
    required = set(eval_res.get('required_keywords', []))
    matched = set(eval_res.get('matched_keywords', []))
    missing = list(required - matched)

    tips = []
    if missing:
        tips.append('Mention: ' + ', '.join(missing) + '.')

    length = eval_res.get('length', 0)
    if length < 10:
        tips.append('Expand your answer with examples or steps.')
    elif length > 120:
        tips.append('Be concise; trim excessive details.')

    conf = eval_res.get('confidence_hint', 0)
    if conf < 0.5:
        tips.append('Try to sound more confident; avoid tentative words.')

    sentiment = eval_res.get('sentiment', 0)
    if sentiment < -0.2:
        tips.append('Avoid negative phrasing; emphasize solutions.')

    if not tips:
        tips = ['Good answer. Add an example to improve further.']

    summary = 'You covered {} out of {} key points.'.format(eval_res.get('num_matched', 0), len(required))

    return {'summary': summary, 'tips': tips}
