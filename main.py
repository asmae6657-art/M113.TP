from data import charger_courses, save_courses
from management import add_course, delete_course, update_enrollment
from display import search_course, display_longest_course, display_courses, display_top_domain


def display_menu():
    print()
    print("========== TRAINING COURSE MANAGEMENT MENU ==========")
    print("1. Ajouter une formation")
    print("2. Supprimer une formation")
    print("3. Rechercher une formation")
    print("4. Afficher la formation la plus longue")
    print("5. Afficher toutes les formations")
    print("6. Modifier le nombre d'inscrits")
    print("7. Afficher le domaine le plus represente")
    print("0. Quitter")
    print("=====================================================")


def main():
    charger_courses()
    while True:
        display_menu()
        choix = input("Enter your choice: ")
        match choix:
            case "1":
                course_id = input("Code formation : ")
                title = input("Intitule : ")
                trainer = input("Formateur : ")
                domain = input("Domaine : ")
                duration = input("Duree en heures : ")
                enrolled = input("Nombre d'inscrits : ")
                capacity = input("Capacite maximale : ")

                if duration.isdigit() and enrolled.isdigit() and capacity.isdigit():
                    c = {
                        "course_id": course_id,
                        "title": title,
                        "trainer": trainer,
                        "domain": domain,
                        "duration_hours": int(duration),
                        "enrolled": int(enrolled),
                        "capacity": int(capacity)
                    }
                    add_course(c)
                else:
                    print("Erreur : la duree, les inscrits et la capacite doivent etre des entiers positifs")

            case "2":
                course_id = input("Code de la formation a supprimer : ")
                delete_course(course_id)

            case "3":
                course_id = input("Code de la formation a rechercher : ")
                search_course(course_id)

            case "4":
                display_longest_course()

            case "5":
                display_courses()

            case "6":
                course_id = input("Code de la formation : ")
                change = input("Variation du nombre d'inscrits (ex: 2 ou -1) : ")
                if change.lstrip("-").isdigit():
                    update_enrollment(course_id, int(change))
                else:
                    print("Erreur : veuillez entrer un nombre entier")

            case "7":
                display_top_domain()

            case "0":
                save_courses()
                print("Donnees sauvegardees. Au revoir !")
                break

            case _:
                print("Choix invalide")


main()