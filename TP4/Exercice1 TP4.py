patient=dict()
patient={"id": "P001",
         "nom": "Ahmed",
         "age": 25,
         "taille": 1.75
         ,"poids": 70.5,   
         "groupe sanguin": "O+"}
print(patient)
print(patient["nom"])
print(patient["age"])
print(patient["groupe sanguin"])
patient.update({"poids":75})
patient.update({"groupe sanguin":"A+"})
patient.update({"sexe":"M"})
patient.pop("taille")
print(patient.keys())
print(patient.values())
for i in patient:
    print(i, ":", patient[i])