# import requests
import json
import urllib.request
import urllib.parse
import requests

MATCHES_URL = "https://jsonmock.hackerrank.com/api/football_matches"
COMPETE_URL = "https://jsonmock.hackerrank.com/api/football_competitions"
params = {"year": 2011, "team1": "Barcelona"}


def fetch_all_req(url, params):
    results = []
    pages, total_pages = 1, 1
    while pages <= total_pages:
        body = requests.get(url, params={**params, "page": pages}).json()
        results.extend(body["data"])
        total_pages = body["total_pages"]
        pages += 1
    return results


# print(fetch_all_req(MATCHES_URL, params))


def getWinnerTotalGoals(competition, year):
    comp = requests.get(COMPETE_URL, params={"name": competition, "year": year}).json()
    winner = comp["data"][0]["winner"]

    filters = {"competition": competition, "year": year}
    home = fetch_all_req(MATCHES_URL, {**filters, "team1": winner})
    away = fetch_all_req(MATCHES_URL, {**filters, "team2": winner})

    return sum(int(m["team1goals"]) for m in home) + sum(
        int(m["team1goals"]) for m in away
    )


print(getWinnerTotalGoals("UEFA Champions League", 2011))


# def fetch_all_url(url, params):
#     results = []
#     pages, total_pages = 1, 1
#     while pages <= total_pages:
#         full_url = url + "?" + urllib.parse.urlencode(params)
#         with urllib.request.urlopen(full_url) as resp:
#             body = json.loads(resp.read())
#             results.extend(body["data"])
#             total_pages = body["total_pages"]
#             pages += 1
#         return results


# print(fetch_all_url(MATCHES_URL, params))

# def get_goals_url(team, year, side):
#     total = 0
#     page = 1
#     total_pages = 1
#     while page <= total_pages:
#         params = {"year": year, side: team, "page": page}
#         full_url = match_url + "?" + urllib.parse.urlencode(params)
#         with urllib.request.urlopen(full_url) as resp:
#             body = json.loads(resp.read())
#         print(body)

#         total_pages = body["total_pages"]
#         # print(total_pages)
#         for match in body["data"]:
#             total += int(match["team1goals"])
#             page += 1
#     return total


# def getTotalGoals(team, year):
#     home = get_goals_url(team, year, "team1")
#     away = get_goals_url(team, year, "team2")
#     return home + away


# print(getTotalGoals("Barcelona", 2011))


# def get_goals_req(team, year, side):
#     total = 0
#     page = 1
#     total_pages = 1
#     while page <= total_pages:
#         params = {"year": year, side: team, "page": page}
#         body = requests.get(url, params=params).json()
#         # print(body)
#         total_pages = body["total_pages"]
#         # print(total_pages)
#         for match in body["data"]:
#             total += int(match["team1goals"])
#             page += 1
#     return total


# def getTotalGoals(team, year):
#     home = get_goals_req(team, year, "team1")
#     away = get_goals_req(team, year, "team2")
#     return home + away


# print(getTotalGoals("Barcelona", 2011))

# params = {"year": 2011, "team1": "Barcelona", "page": 1}

# body = requests.get(
#     url, params=params
# ).json()  # call the API, turn the JSON into a dict

# total = 0
# for match in body["data"]:
#     total += int(match["team1goals"])

# print(total)

# print(body)
# print(body["page"], body["total_pages"])  # which page, and how many pages in total
# print(len(body["data"]))  # how many matches on this page
# print(body["data"][0])  # look at one match, to see the field names
