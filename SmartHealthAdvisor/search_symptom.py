def search_symptom(keyword, symptoms):
    return [s for s in symptoms if keyword.lower() in s.lower()]
