import re
try:
    import spacy
    nlp = spacy.load('en_core_web_sm')
except Exception:
    nlp = None

AADHAAR_REGEX = r'\b\d{4}\s?\d{4}\s?\d{4}\b'
PAN_REGEX = r'\b[A-Z]{5}[0-9]{4}[A-Z]\b'
DOB_REGEX = r'\b(?:\d{1,2}[\-/]\d{1,2}[\-/]\d{2,4})\b'

def extract_entities(text):
    out = {'name':None,'dob':None,'address':None,'aadhaar':None,'pan':None}
    aad = re.search(AADHAAR_REGEX, text)
    if aad:
        out['aadhaar'] = aad.group(0)
    pan = re.search(PAN_REGEX, text)
    if pan:
        out['pan'] = pan.group(0)
    dob = re.search(DOB_REGEX, text)
    if dob:
        out['dob'] = dob.group(0)

    if nlp:
        doc = nlp(text)
        for ent in doc.ents:
            if ent.label_ == 'PERSON' and not out['name']:
                out['name'] = ent.text
            if ent.label_ in ('GPE','LOC','FAC') and not out['address']:
                out['address'] = ent.text
    return out
