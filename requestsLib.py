# import the requests library
import requests
from requests.exceptions import HTTPError, Timeout

# Use requests to issue a standard HTTP GET request


def main():
    # Use requests to issue a standard HTTP GET request
    try:
        url = "http://httpbin.org/status/404"
        # url = "http://httpbin.org/delay/5"
        result = requests.get(url, timeout=2)
        # raise_for_status will throw an exception if an HTTP error
        # code was returned as part of the response
        result.raise_for_status()
        printResults(result)
    except HTTPError as err:
        print("Error: {0}".format(err))
    except Timeout as err:
        print("Request timed out: {0}".format(err))


# using the requests library to access internet data


# def main():
#     # Access a URL that requires authentication - the format of this
#     # URL is that you provide the username/password to auth against
#     url = "http://httpbin.org/basic-auth/JoeMarini/MySecretWord"

#     # Create a credentials object using HTTPBasicAuth
#     myCreds = HTTPBasicAuth("JoeMarini", "MySecretWord")

#     # Issue the request with the authentication credentials
#     result = requests.get(url, auth=myCreds)
#     printResults(result)


# using the requests library to access internet data


# def main():
#     # Use requests to issue a standard HTTP GET request
#     url = "http://httpbin.org/xml"
#     result = requests.get(url)
#     printResults(result)

#     # Send some parameters to the URL via a GET request
#     # Note that requests handles this for you, no manual encoding
#     dataValues = {"key1": "value1", "key2": "value2"}
#     url = "http://httpbin.org/get"
#     result = requests.get(url, params=dataValues)

#     # url = "http://httpbin.org/post"
#     # result = requests.post(url, data=dataValues)

#     printResults(result)

#     # Pass a custom header to the server
#     url = "http://httpbin.org/get"
#     headerValues = {"User-Agent": "Joe Marini App / 1.0.0"}
#     result = requests.get(url, headers=headerValues)
#     printResults(result)


def printResults(resData):
    print(f"Result code: {resData.status_code}")
    print("\n")

    print("Headers: ----------------------")
    print(resData.headers)
    print("\n")

    print("Returned data: ----------------------")
    print(resData.text)


if __name__ == "__main__":
    main()
