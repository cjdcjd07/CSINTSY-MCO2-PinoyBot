import re

def extract_features(token, prev_token=None):    
    lower = token.lower() 
    
    # Get the dict of features given the word and the previous.
    return {
        'is_prev_period': prev_token in {'.', '!', '?'},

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
        'prefix4': lower[:4],
        'suffix2': lower[-2:],
        'suffix3': lower[-3:],
        'suffix4': lower[-4:],
        
        # --- Orthographic Features --- #
        
        # Letters absent in native Tagalog orthography (c, f, j, q, v, x, z) -> strong ENG/OTH signal
        'has_foreign_char': any(c in 'cfjqvxz' for c in lower), 
        
        # English consonant digraphs & doubled vowels/consonants rare in Filipino
        'has_eng_cluster': bool(re.search(r'(th|sh|ch|ck|ph|wh|gh|qu|oo|ee|ll|ss|tt)', lower)), 
        
        # Filipino 'ng' digrapher hyphenated affix (e.g., "nag-march") -> strong FIL signal
        'has_fil_cue': ('ng' in lower) or ('-' in token and len(token) > 1), 
        
        # Mid-sentence Title Case (not after . ! ?) -> catches proper nouns for OTH
        'is_mid_cap': (token[0].isupper() and not token.isupper() and prev_token not in {None, '.', '!', '?'}), 
        
        # Contractions & possessives (don't, it's, I'm, can't) -> strong ENG signal
        'has_apostrophe': "'" in token or "’" in token, 
        
        # Filipino words almost always end in a vowel or {k, g, m, n, ng, p, r, s, t, w, y}.
        # Words ending in {b, c, d, f, j, l, q, v, x, z} (e.g., job, loud, half, call, box) -> ENG/OTH
        'has_non_fil_ending': bool(lower) and (lower[-1] in 'bcdfjlqvxz'), 
        
        # Social media / web tokens (@user, #tag, http..., www.) -> clean OTH anchor
        'is_social_or_url': token.startswith(('@', '#', 'http://', 'https://', 'www.')), 
        
        # Internal uppercase after index 0 (e.g., iPhone, YouTube, TikTok, McDo) -> OTH proper nouns 
        'has_internal_cap': len(token) > 1 and any(c.isupper() for c in token[1:]) and not token.isupper(), 
        
        # Common English-only ending (requires len > 4 to avoid short words)
        'has_eng_suffix': len(lower) > 4 and bool(re.search(r'(tion|sion|ment|ness|able|ible|less|ful|ous|ive|ing|ed|ly|est|ism|ist)$', lower)), 
        
        # Preceding token is lowercase -> clean signal that a capitalized current token is mid-sentence (OTH)
        'prev_is_lower': bool(prev_token) and prev_token[0].islower(), 
    } 