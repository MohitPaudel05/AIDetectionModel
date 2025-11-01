import joblib
import re
import os

# Load the trained RandomForest model
MODEL_PATH = "ai_detector_model_final.pkl"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model file '{MODEL_PATH}' not found. Make sure the model is saved correctly.")

clf = joblib.load(MODEL_PATH)

def extract_features(js_code):
    """
    Extract features from a JavaScript code snippet for AI vs Human classification.
    """
    code = str(js_code).strip()
    lines = code.split('\n')
    num_lines = len(lines)
    num_chars = len(code)

    # Avoid division by zero
    if num_lines == 0:
        num_lines = 1

    # Comment density
    num_comments = sum(1 for line in lines if line.strip().startswith('//') or '/*' in line)
    comment_density = num_comments / num_lines

    # Variable names
    vars_found = re.findall(r'\b([a-zA-Z_][a-zA-Z0-9_]*)\b', code)
    avg_var_length = sum(len(v) for v in vars_found) / len(vars_found) if vars_found else 0
    num_generic_vars = sum(1 for v in vars_found if v in ["temp", "var1", "x", "y", "arr", "num", "n"])

    # AI patterns
    ai_patterns = [r'reduce\(', r'split\(\)\\.reverse\(\)\\.join', r'Math\.max', r'Math\.min']
    repeated_patterns = sum(len(re.findall(p, code)) for p in ai_patterns)

    # Human features
    num_functions = len(re.findall(r'\bfunction\b', code))
    num_console_logs = len(re.findall(r'console\.log', code))
    avg_line_length = sum(len(l) for l in lines) / num_lines

    return [
        num_chars, num_lines, comment_density, avg_var_length, num_generic_vars,
        repeated_patterns, num_functions, num_console_logs, avg_line_length
    ]

def predict_js_code(js_code):
    """
    Predict whether the given JavaScript code is written by AI or Human.
    Returns:
        pred: "AI" or "Human"
        human_prob: probability for Human (%)
        ai_prob: probability for AI (%)
    """
    features = extract_features(js_code)
    prob = clf.predict_proba([features])[0]  # [Human_prob, AI_prob]

    human_prob = prob[0] * 100
    ai_prob = prob[1] * 100
    pred = "AI" if ai_prob > human_prob else "Human"

    return pred, human_prob, ai_prob
