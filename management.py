from data import courses


def add_course(course):
    for c in courses:
        if c["course_id"] == course["course_id"]:
            print("Ce code existe deja")
            return

    if course["duration_hours"] <= 0 or course["capacity"] <= 0:
        print("Duree ou capacite incorrecte")
        return

    if course["enrolled"] < 0 or course["enrolled"] > course["capacity"]:
        print("Nombre d'inscrits incorrect")
        return

    courses.append(course)
    print("Formation ajoutee")


def delete_course(course_id):
    for c in courses:
        if c["course_id"] == course_id:
            courses.remove(c)
            print("Formation supprimee")
            return

    print("Formation introuvable")


def update_enrollment(course_id, change):
    for c in courses:
        if c["course_id"] == course_id:
            x = c["enrolled"] + change
            if x < 0 or x > c["capacity"]:
                print("Modification impossible")
            else:
                c["enrolled"] = x
                print("Nombre d'inscrits :", x)
            return

    print("Formation introuvable")
from data import courses


def add_course(course):
    for c in courses:
        if c["course_id"] == course["course_id"]:
            print("Ce code existe deja")
            return

    if course["duration_hours"] <= 0 or course["capacity"] <= 0:
        print("Duree ou capacite incorrecte")
        return

    if course["enrolled"] < 0 or course["enrolled"] > course["capacity"]:
        print("Nombre d'inscrits incorrect")
        return

    courses.append(course)
    print("Formation ajoutee")


def delete_course(course_id):
    for c in courses:
        if c["course_id"] == course_id:
            courses.remove(c)
            print("Formation supprimee")
            return

    print("Formation introuvable")


def update_enrollment(course_id, change):
    for c in courses:
        if c["course_id"] == course_id:
            x = c["enrolled"] + change
            if x < 0 or x > c["capacity"]:
                print("Modification impossible")
            else:
                c["enrolled"] = x
                print("Nombre d'inscrits :", x)
            return

    print("Formation introuvable")
