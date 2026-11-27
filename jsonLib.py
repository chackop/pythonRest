# import the requests library
import requests
import json
from json import JSONDecodeError


# Process JSON data returned from a server


def main():
    # define a string of JSON code
    jsonStr = """{
            "sandwich" : "Reuben",
            "toasted" : true,
            "toppings" : [
                "Thousand Island Dressing",
                "Sauerkraut",
                "Pickles"
            ],
            "price" : 8.99
        }"""

    try:
        # parse the JSON data using loads
        data = json.loads(jsonStr)

        # print information from the data structure
        print("Sandwich: " + data["sandwich"])
        if data["toasted"]:
            print("And it's toasted!")
        for topping in data["toppings"]:
            print("Topping: " + topping)
    except JSONDecodeError as err:
        print("Whoops, JSON Decoding error:")
        print(err.msg)
        print(err.lineno, err.colno)


# Process JSON data returned from a server dumps


# def main():
#     # define a python ditcionary
#     pythonData = {
#         "sandwich": "Reuben",
#         "toasted": True,
#         "toppings": ["Thousand Island Dressing", "Sauerkraut", "Pickles"],
#         "price": 8.99,
#     }

#     # serialize to JSON using dumps
#     jsonStr = json.dumps(pythonData, indent=4)

#     # print the resulting JSON string
#     print("JSON Data: --------")
#     print(jsonStr)


# using the requests library to access internet data


# def main():
#     # Use requests to issue a standard HTTP GET request
#     url = "http://httpbin.org/json"
#     result = requests.get(url)

#     # Use the built-in JSON function to return parsed data
#     dataobj = result.json()
#     print(json.dumps(dataobj, indent=4))

#     # Access data in the python object
#     print(list(dataobj.keys()))

#     print(dataobj["slideshow"]["title"])
#     print("There are {0} slides".format(len(dataobj["slideshow"]["slides"])))


# Process JSON data returned from a server


# def main():
#     # define a string of JSON code
#     jsonStr = """{
#             "sandwich" : "Reuben",
#             "toasted" : true,
#             "toppings" : [
#                 "Thousand Island Dressing",
#                 "Sauerkraut",
#                 "Pickles"
#             ],
#             "price" : 8.99
#         }"""

#     # parse the JSON data using loads
#     data = json.loads(jsonStr)

#     # print information from the data structure
#     print("Sandwich: " + data["sandwich"])
#     if data["toasted"]:
#         print("And it's toasted!")
#     for topping in data["toppings"]:
#         print("Topping: " + topping)


if __name__ == "__main__":
    main()
