# structure d'une formation
course = {"course_id": "F001", "title": "Python", "trainer": "Lahbib", "domain": "Informatique",
          "duration_hours": 30, "enrolled": 12, "capacity": 20}

courses = []

# remplir la liste avec le fichier
def charger_courses():
    with open("training.txt", "r", encoding="utf-8") as f:
        for line in f:
            t = line.strip().split(",")
            if len(t) == 7:
                c = {"course_id": t[0], "title": t[1], "trainer": t[2], "domain": t[3],
                     "duration_hours": int(t[4]), "enrolled": int(t[5]), "capacity": int(t[6])}
                courses.append(c)

# sauvegarder la liste dans le fichier
def save_courses():
    with open("training.txt", "w", encoding="utf-8") as f:
        for c in courses:
            f.write(f"{c['course_id']},{c['title']},{c['trainer']},{c['domain']}, {c['duration_hours']},{c['enrolled']},{c['capacity']}\n")







