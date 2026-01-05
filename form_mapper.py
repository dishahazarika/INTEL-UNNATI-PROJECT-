TEMPLATES = {
    'generic_id': [
        ('full_name','name'),
        ('date_of_birth','dob'),
        ('address','address'),
        ('aadhaar_number','aadhaar'),
        ('pan','pan'),
    ]
}

def map_to_form(entities, template='generic_id'):
    mapping = TEMPLATES.get(template, [])
    out = {}
    for field, key in mapping:
        out[field] = entities.get(key)
    return out
