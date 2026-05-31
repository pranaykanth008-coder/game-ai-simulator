def calculate_score(eval_res):
    """Combine metrics to produce a 0-100 score for a single answer."""
    # keyword match weight
    req = len(eval_res.get('required_keywords', []))
    matched = eval_res.get('num_matched', 0)
    kw_score = (matched / req) if req else 0

    # length score (encourage moderate length)
    length = eval_res.get('length', 0)
    if length < 10:
        len_score = 0.4
    elif length < 40:
        len_score = 0.9
    else:
        len_score = 0.7

    # confidence and sentiment factor
    conf = eval_res.get('confidence_hint', 0.5)
    sentiment = eval_res.get('sentiment', 0)
    sentiment_factor = 1.0 + (sentiment * 0.1)
    code_bonus = eval_res.get('code_bonus', 0.0)

    raw = (0.65 * kw_score + 0.2 * len_score + 0.1 * conf + 0.05 * code_bonus) * sentiment_factor
    score = max(0, min(100, int(raw * 100)))
    return score
