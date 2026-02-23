import csv

with open("exo1/contacts.csv", newline="") as csvfile:
    contactreader = csv.reader(csvfile, delimiter=";", quotechar="|")
    for person in contactreader:
        firtsname = person[0]
        lastname = person[1]
        tel = person[2]
        email = person[3]

        print(f"Prenom: {firtsname} / Nom: {lastname} / Tel: {tel} / Email: {email}")
