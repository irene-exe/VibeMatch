# FEATURES:
# load a custom amount of stickers from JSON
# send a msg and returns matching stickers

import json, pathlib


data = []
def retrive_sticker_data():
    global data
    with open("retrival.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    
def recommendation(text_msg):
    global data
    for sticker in data:
        # disjoint is used bc it's the fastest way to compare whether 2 lists have similar items
        # time complexity: O(n + m)
        # it's faster than intersection bc it short-circuits, doesn't rebuild a new list of similar items, and only returns a t/f
        if (not text_msg.isdisjoint(sticker["tags"])):
            print("the text msg matches with: " + sticker["id"])


def main():
    retrive_sticker_data()
    while True:
        text_msg = str(input("text message: ")).strip().lower()
        print(text_msg)

        if (not data):
            print("no stickers avaliable. please import a sticker first.")
        elif (not text_msg):
            print("please enter a valid text: ")
        else:
            text_msg = set(text_msg.split())
            break
    
    recommendation(text_msg)
    

# automatic/standard entry point if the file is directly executed
if __name__ == "__main__":
    main()

