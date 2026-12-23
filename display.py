from data import courses


def search_course(course_id):
    for c in courses:
        if c["course_id"] == course_id:
            print("Code :", c["course_id"])
            print("Titre :", c["title"])
            print("Domaine :", c.get("domain", "Non specifie"))
            print("Duree :", c["duration_hours"], "h")
            print("Inscrits :", c["enrolled"], "/", c["capacity"])
            return
    print("Formation introuvable")


def display_longest_course():
    if len(courses) == 0:
        print("Aucune formation disponible")
        return

    longest = courses[0]
    for c in courses:
        if c["duration_hours"] > longest["duration_hours"]:
            longest = c

    print("Formation la plus longue :", longest["title"])
    print("Code :", longest["course_id"])
    print("Duree :", longest["duration_hours"], "h")


def display_courses():
    if len(courses) == 0:
        print("Aucune formation disponible")
        return

    for c in courses:
        print("-" * 35)
        print("Code :", c["course_id"])
        print("Titre :", c["title"])
        print("Domaine :", c.get("domain", "Non specifie"))
        print("Duree :", c["duration_hours"], "h")
        print("Inscrits :", c["enrolled"], "/", c["capacity"])
    print("-" * 35)


def display_top_domain():
    if len(courses) == 0:
        print("Aucune formation disponible")
        return

    counts = {}
    for c in courses:
        dom = c.get("domain", "Non specifie")
        counts[dom] = counts.get(dom, 0) + 1

    top_dom = None
    max_nb = 0
    for dom, nb in counts.items():
        if nb > max_nb:
            max_nb = nb
            top_dom = dom

    print("Domaine le plus represente :", top_dom, "(", max_nb, "formations )")
