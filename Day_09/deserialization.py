import json
json_var = """
{
    "Country":{
        "name" : "India",
        "languages_spoken" : [
            {
                "names" : ["Hindi","Marathi","Engilsh"]
            }
        ]
    }
} """

var = json.loads(json_var)
print(var)
