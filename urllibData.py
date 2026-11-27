# import the request, error, and status modules
import urllib.request
from urllib.error import HTTPError, URLError
from http import HTTPStatus
import urllib.parse

# handling errors and status codes


def main():
    url = "http://no-such-server.org"  # will generate a URLError
    # url = "http://httpbin.org/status/404"  # will generate an HTTPError
    # url = "http://httpbin.org/html"         # should work with no errors

    # use exception handling to attempt the URL access
    try:
        result = urllib.request.urlopen(url)
        print(f"Result code: {result.status}")
        if result.getcode() == HTTPStatus.OK:
            print(result.read())
    # occurs when the server returns a non-success error code
    except HTTPError as err:
        print(f"Error: {err.code}")
    # occurs when something is wrong with the URL itself
    except URLError as err:
        print(f"Yeah, that server is bunk. {err.reason}")


# Send data to a server using urllib


# def main():
#     url = "http://httpbin.org/get"

#     # create some data to pass to the GET request
#     args = {"name": "Joe Marini", "is_author": True}
#     # the data needs to be url-encoded before passing as arguments
#     data = urllib.parse.urlencode(args)

#     # issue the request with the data params as part of the URL
#     # result = urllib.request.urlopen(url + "?" + data)

#     # issue the request with a data parameter to use POST
#     url = "http://httpbin.org/post"
#     data = data.encode()
#     result = urllib.request.urlopen(url, data=data)

#     print("Result code: {0}".format(result.status))
#     print("Returned data: ----------------------")
#      print(result.read().decode("utf-8"))


# using urllib to request data

# def main():
#     # the URL to retrieve our sample data from
#     url = "http://httpbin.org/xml"

#     # open the URL and retrieve some data
#     result = urllib.request.urlopen(url)

#     # Print the result code from the request, should be 200 OK
#     print("Result code: {0}".format(result.status))

#     # print the returned data headers
#     print("Headers: ----------------------")
#     print(result.getheaders())

#     # print the returned data itself
#     print("Returned data: ----------------------")
#     print(result.read().decode("utf-8"))

if __name__ == "__main__":
    main()
