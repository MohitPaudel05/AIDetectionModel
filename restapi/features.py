import re

def extract_features(code: str):
    code = str(code).strip()
    lines = code.split('\n')
    num_lines = len(lines)
    num_chars = len(code)

    num_comments = sum(1 for line in lines if line.strip().startswith('//') or '/*' in line)
    comment_density = num_comments / max(num_lines, 1)

    vars_found = re.findall(r'\b([a-zA-Z_][a-zA-Z0-9_]*)\b', code)
    avg_var_length = sum(len(v) for v in vars_found) / len(vars_found) if vars_found else 0
    num_generic_vars = sum(1 for v in vars_found if v in ["temp", "var1", "x", "y", "arr", "num", "n"])

    ai_patterns = [r'reduce\(', r'split\(\)\\.reverse\(\)\\.join', r'Math\.max', r'Math\.min']
    repeated_patterns = sum(len(re.findall(p, code)) for p in ai_patterns)

    num_functions = len(re.findall(r'\bfunction\b', code))
    num_console_logs = len(re.findall(r'console\.log', code))
    avg_line_length = sum(len(l) for l in lines) / num_lines if num_lines else 0

    return [
        num_chars, num_lines, comment_density, avg_var_length, num_generic_vars,
        repeated_patterns, num_functions, num_console_logs, avg_line_length
    ]
