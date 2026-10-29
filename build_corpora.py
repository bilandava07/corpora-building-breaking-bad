import json
from args_parser import parse_arguments

SEPARATOR_WIDTH = 90

# iterate over keys

# each key contains a dict 


# data.get("key_name", {}) 

def print_separator():
    print("-" * SEPARATOR_WIDTH)


def list_dict_contents(dict_to_list):
    if not dict_to_list:
        return
    else:
        for key in dict_to_list:
            print(key)
            list_dict_contents(dict_to_list.get(key, {}))



def main(args):
    # json -> python dict
    with open(args.decrypted_input_file, 'r') as file:
        data = json.load(file)

    seasons_to_process = args.seasons

    seasons = data["seasons"]

    for season in seasons:
        season_id = season["id"]

        # Only process the seasons the user specified in the args
        if season_id not in seasons_to_process:
            continue

        print_separator()
        print(f"Processing season: {season_id}")
        print_separator()


        for episode in season["episodes"]:

            print(f"Episode: {episode["id"]}")

            speech_segments = episode["data"]["speech_segments"]

            corpus = ""

            for segment in speech_segments:
                if segment["speaker"] == "Walter White":
                    corpus += segment["text"] + " "

            print_separator()
            print(corpus)
            print_separator()







    #list_dict_contents(data)



# Walter ONLY untagged


# ALL EXCEPT Walter untagged



# All tagged 





if __name__ == '__main__':
    args = parse_arguments()
    main(args)




    
