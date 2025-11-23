def count_selected(symptom_vars):
    return sum(var.get() for var in symptom_vars.values())
