def calculate_age(birth_year):
    import datetime
    current_year = datetime.datetime.now().year
    return current_year - birth_year
