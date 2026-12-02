import re

def extract_features(token, prev_token=None):    
    lower = token.lower() 
    
    # Get the dict of features given the word and the previous.
    return {
        'is_prev_period': prev_token == {'.', '!', '?'},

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
        
        # 1. Letters absent in native Tagalog orthography (c, f, j, q, v, x, z) -> strong ENG/OTH signal
        'has_foreign_char': any(c in 'cfjqvxz' for c in lower), 
        # 2. English consonant digraphs & doubled vowels/consonants rare in Filipino
        'has_eng_cluster': bool(re.search(r'(th|sh|ch|ck|ph|wh|gh|qu|oo|ee|ll|ss|tt)', lower)), 
        # 3. Filipino 'ng' digrapher hyphenated affix (e.g., "nag-march") -> strong FIL signal
        'has_fil_cue': ('ng' in lower) or ('-' in token and len(token) > 1), 
        # 4. Mid-sentence Title Case (not after . ! ?) -> catches proper nouns for OTH
        'is_mid_cap': (token[0].isupper() and not token.isupper() and prev_token not in {None, '.', '!', '?'}), 
    } 