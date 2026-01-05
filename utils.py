import re
def clean_text(t):
    return re.sub(r'\s+', ' ', t).strip()
