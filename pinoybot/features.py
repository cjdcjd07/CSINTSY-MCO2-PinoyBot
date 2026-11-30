import re

def extract_features(token, prev_token=None):    
    
    
    lower = token.lower() 
    
    # Get the dict of features given the word and the previous.
    return {
        'is_prev_period': prev_token == '.',

        'length': len(token),

        'is_digit': token.isdigit(),
        'has_digit': any(c.isdigit() for c in token),

        # Use regex instead of isalnum()to avoid foreign characters.
        'has_non-alpha-': not re.fullmatch(r"[a-zA-ZñÑ-]+", token),
        'has_enye': bool(re.search(r"[ñÑ]", token)),

        'vowel_ratio': sum(c in 'aeiouAEIOU' for c in token) / len(token),

        'is_first_capitalized': token[0].isupper(),
        'is_all_capitalized': token.isupper(),

        'prefix2': lower[:2],
        'prefix3': lower[:3],
        'suffix2': lower[-2:],
        'suffix3': lower[-3:],
    }