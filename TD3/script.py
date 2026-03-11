import requests
import csv
import xml.etree.ElementTree as ET

AUTH_API_URL = "https://automation.webanimus.com/webhook-test/xmlgames-auth"
API_URL = "https://automation.webanimus.com/webhook/xmlgames"
LOCAL_XML_FILE = "games.xml"

# Authentication credentials
AUTH_USER = "python-data-b2"
AUTH_PASSWORD = "Calzone-Octane7-Cod-Drainage-Catchable"


def fetch_xml():
    """Try authenticated API first, then unauthenticated, then local file."""

    # 1st attempt: authenticated API
    try:
        print("Trying authenticated API...")
        response = requests.get(AUTH_API_URL, auth=(AUTH_USER, AUTH_PASSWORD))
        if response.status_code == 200:
            print("Connected to authenticated API successfully.")
            return ET.fromstring(response.content)
        else:
            print(f"Authenticated API failed with status {response.status_code}.")
    except requests.RequestException as e:
        print(f"Authenticated API error: {e}")

    # 2nd attempt: unauthenticated API
    try:
        print("Trying unauthenticated API...")
        response = requests.get(API_URL)
        if response.status_code == 200:
            print("Connected to unauthenticated API successfully.")
            return ET.fromstring(response.content)
        else:
            print(f"Unauthenticated API failed with status {response.status_code}.")
    except requests.RequestException as e:
        print(f"Unauthenticated API error: {e}")

    # 3rd attempt: local XML file
    try:
        print(f"Trying local XML file: {LOCAL_XML_FILE}...")
        tree = ET.parse(LOCAL_XML_FILE)
        print("Local XML file loaded successfully.")
        return tree.getroot()
    except FileNotFoundError:
        print(f"Local XML file '{LOCAL_XML_FILE}' not found.")
    except ET.ParseError as e:
        print(f"Error parsing local XML file: {e}")

    return None


def export(root):
    with open("TD3/gamelist.csv", "w", newline="") as csvfile:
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

            spamwriter.writerow(
                [name_game, publich_year, number_player, game_time, game_average]
            )
    print("fichier gamelist.csv créé")


# Main
root = fetch_xml()

if root is not None:
    export(root)
else:
    print("All data sources failed. Could not generate CSV.")
