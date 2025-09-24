import json

def populate():
    with (open("data.json", "w") as file):
        json_data = dict(
            English={
                        1: "One",
                        2: "Two"},
            Spanish={
                        1: "Uno",
                        2: "Dos"},
            French={
                        1: "Un",
                        2: "Deux"})
        print(json_data)
        #file.write(json.dumps(json_data, indent=4))
        json.dump(json_data, file, indent=4)

def gather():
    with open("data.json", "r") as file:
        data = json.load(file)
        print(data)
    return data

def update(new_data):
    data = gather()
    with open("data.json", "w") as file:
        data.update(new_data)
        json.dump(data, file, indent=4)

def find(key, num):
    data = gather()
    return data[key][num]

populate()
gather()
update({"German": {1: "Eins", 2: "Zwei"}})
gather()
print(f"{find("French", str(1)) = }")
print(f"{find("Spanish", str(1)) = }")