import json

food_ratings = {"organic dog food":2, "human food":10}
json.dumps(food_ratings)
print(food_ratings)

person = {
    "name" : "Mrunal",
    "IsTall" : True,
    "hobbies" : ["sleeping","travelling","coding"],
    "age" : 20,
    "address" : {
        "work" : "Navi Mumbai",
        "home" : ["India","Mumbai"]
    },
    "friends" : [
    {
        "name" : "Minal",
        "hobbies" : ["travelling","cooking"]
    },
    {
        "name" : "Manasi",
        "hobbies" : ["singing","binge"]
    }
    ],
}
with open("hello_person.json",mode='w',encoding="utf = 8") as write_file:
    json.dump(person,write_file)