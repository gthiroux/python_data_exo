import requests
import csv
import xml.etree.ElementTree as ET

# connection to the API
reponse_api = requests.get("https://automation.webanimus.com/webhook/xmlgames")
# checked the response of API; if the response is 200 then you are connected, else you are a error
if reponse_api.status_code == 200:
    root = ET.fromstring(reponse_api.content)
    # creation of a csv file named gamelist
    with open("gamelist.csv", "w", newline="") as csvfile:
        spamwriter = csv.writer(
            csvfile, delimiter=";", quotechar="|", quoting=csv.QUOTE_MINIMAL
        )
        spamwriter.writerow(
            ["TITLE"]
            + ["PUBLISHED YEAR"]
            + ["NUMBER PLAYERS"]
            + ["PLAY TIME"]
            + ["AVERAGE "]
        )
        # find in the XML the required information
        for child in root.findall("item"):
            name_game = child.find("name").text
            publich_year = child.find("yearpublished").text
            min_player = child.find("stats").get("minplayers")
            max_player = child.find("stats").get("maxplayers")
            game_time_min = child.find("stats").get("minplaytime")
            game_time_max = child.find("stats").get("maxplaytime")
            game_average = round(float(child.find(".//average").get("value")))

            if min_player == max_player:
                number_player = max_player
            else:
                number_player = f"{min_player}-{max_player}"

            if game_time_max == game_time_min:
                game_time = game_time_max
            else:
                game_time = f"{game_time_min}-{game_time_max}"
            """
            print(
                f"name:{name_game},publish year:{publich_year},player:{number_player},game time:{game_time},average:{game_average}"
            )
            print("-------")
            """
            spamwriter.writerow(
                [name_game, publich_year, number_player, game_time, game_average]
            )

else:
    print(reponse_api.text)
