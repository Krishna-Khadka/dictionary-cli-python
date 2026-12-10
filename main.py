import requests

word = input('Enter your word: ')

url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"

try:
    response = requests.get(
    url,
    timeout=10
    )

    if response.status_code == 200:
        data = response.json()
        # print(data)

        entry = data[0]

        # Display word and pronunciation
        print("Word: ", entry["word"])
        print("Phonetic: ", entry["phonetic"])

        # Extract all meanings
        meanings = entry["meanings"]

        for meaning in meanings:
            print("\nPart of Speech:", meaning["partOfSpeech"])

            # Extract all definitions
            definitions = meaning["definitions"]

            for definition in definitions:

                print("Definition:", definition["definition"])

                # Display example if available
                if "example" in definition:
                    print("Example:", definition["example"])

    elif response.status_code == 404:
        print("Sorry! Word not found.")

except requests.exceptions.Timeout:
    print("Request timed out. Please try again.")

except requests.exceptions.RequestException as error:
    print("Network error:", error)

