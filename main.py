import csv

def read_data(file_name):
    data = {}
    with open(file_name, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=";")
        for ord, ordklasse in reader:
            data.setdefault(ord, []).append(ordklasse)
            #https://www.w3schools.com/python/ref_dictionary_setdefault.asp
    return data


ordbog_dict = read_data("ordbog.csv")
print(ordbog_dict["gymnasium"])
