import xml.dom.minidom
import requests
from lxml import etree


# Use the lxml library to parse a document in memory


def main():
    slideCount = 0
    itemCount = 0

    # retrieve the XML data using the requests library
    url = "http://httpbin.org/xml"
    result = requests.get(url)

    # build a doc structure using the ElementTree API
    doc = etree.fromstring(result.content)
    print(doc.tag)

    # Access the value of an attribute
    print(doc.attrib["title"])

    # Iterate over tags
    for elem in doc.findall("slide"):
        print(elem.tag)

    # Create a new slide
    newSlide = etree.SubElement(doc, "slide")
    newSlide.text = "This is a new slide"

    # Count the number of slides
    slideCount = len(doc.findall("slide"))
    itemCount = len(doc.findall(".//item"))

    print("There were {0} slide elements".format(slideCount))
    print("There were {0} item elements".format(itemCount))


# Use the XML DOM to parse a document in memory


# def main():
#     # retrieve the XML data using the requests library
#     url = "http://httpbin.org/xml"
#     result = requests.get(url)

#     # parse the returned content into a DOM structure
#     domtree = xml.dom.minidom.parseString(result.text)
#     rootnode = domtree.documentElement

#     # display some information about the content
#     print("The root element is '{0}'".format(rootnode.nodeName))
#     print("Title '{0}'".format(rootnode.getAttribute("title")))
#     items = domtree.getElementsByTagName("item")
#     print("There are {0} item tags".format(items.length))

#     # manipulate the content in memory
#     # create a new item tag
#     newItem = domtree.createElement("item")
#     # add some text to the item
#     newItem.appendChild(domtree.createTextNode("New item from code"))
#     # now add the item to the first slide
#     firstSlide = domtree.getElementsByTagName("slide")[0]
#     firstSlide.appendChild(newItem)

#     # Now count the item tags again
#     items = domtree.getElementsByTagName("item")
#     print("Now there are {0} item tags".format(items.length))


if __name__ == "__main__":
    main()
