import spacy

# Load spaCy's English model
nlp = spacy.load("en_core_web_sm")

def extract_entities(text):
    doc = nlp(text)
    entities = []

    for ent in doc.ents:
        cleaned_text = ent.text.strip()
        # Filter out useless junk
        if len(cleaned_text) > 2 and not cleaned_text.isdigit() and cleaned_text.lower() not in {"more", "year", "years", "one", "two", "three"}:
            entities.append((cleaned_text, ent.label_))

    return entities
