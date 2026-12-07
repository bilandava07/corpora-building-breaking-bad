import json
from pathlib import Path
from enum import Enum
from args_parser import parse_arguments
import re

SEPARATOR_WIDTH = 80

class ExtractionOption(Enum):
    ALL_TAGGED = "all_tagged"
    ONLY_WALTER_UNTAGGED = "only_walter_untagged"
    EXCEPT_WALTER_UNTAGGED = "all_except_walter_untagged"
    ALL_TAGGED_WALTER_WORDS_REMOVED = "all_tagged_walter_words_removed"



def write_to_file(file_path : Path, data : str):
    file_path.parent.mkdir(parents=True, exist_ok=True)   # create if doesn't exist
    with open(file_path, 'w') as file:
        file.write(data)

    print(f"Saved to: {file_path}")

def speaker_tag(name: str) -> str:
    ''' Slugify and uppercase the speaker tag so that SketchEngine does not pick it up'''
    slug = re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_").upper()
    return f"[{slug}]: " 

def clean_dialogue_text(input_text: str) -> str:
    # < anything  > is removed
    input_text = re.sub(r"<.*?>", "", input_text)

    # one or more spaces replaces with just one
    input_text = re.sub(r"\s+", " ", input_text)

    # fix the " Hello <> ?" " Hello ?" problem
    input_text = re.sub(r"\s+(?P<punctuation_mark>[?.!:;,])", r"\g<punctuation_mark>", input_text)

    input_text = input_text.strip()

    return input_text



def extract_corpus_data(speech_segments : list[dict], extraction_option: ExtractionOption) -> str:
    corpus = ""

    last_speaker = ""

    for segment in speech_segments:

        text_to_add = clean_dialogue_text(segment["text"])

        if not text_to_add:
            continue

        text_to_add += " " 

        speaker = segment["speaker"]

        if extraction_option is ExtractionOption.ONLY_WALTER_UNTAGGED:
            if speaker == "Walter White":
                corpus += text_to_add

        elif extraction_option is ExtractionOption.EXCEPT_WALTER_UNTAGGED:
            if speaker != "Walter White":
                corpus += text_to_add

        elif extraction_option is ExtractionOption.ALL_TAGGED:
            if speaker != last_speaker:
                corpus += speaker_tag(speaker) + text_to_add
            else:
                corpus += text_to_add

            last_speaker = speaker

        elif extraction_option is ExtractionOption.ALL_TAGGED_WALTER_WORDS_REMOVED:
            if speaker != last_speaker:
                # replace Walter's actual words, while preserving the speaker tag
                # (used for pronouns searches of other presentation such you are or he is)
                if speaker == "Walter White":
                    text_to_add = "[...] "
                corpus += speaker_tag(speaker) + text_to_add
            else:
                if speaker != "Walter White":
                    corpus += text_to_add

            last_speaker = speaker

    return corpus


def build_corpus(
    speech_segments : list[dict],
    extraction_option: ExtractionOption,
    output_path: Path
    ):

    corpus = extract_corpus_data(speech_segments, extraction_option)
    write_to_file(output_path, corpus)


def print_separator():
    print("-" * SEPARATOR_WIDTH)


def main(args):
    # json -> python dict
    with open(args.decrypted_input_file, 'r') as file:
        data = json.load(file)

    seasons_to_process = args.seasons

    seasons = data["seasons"]

    for season in seasons:
        season_id = season["id"]
        season_dir_name = f"S{season_id:02}"

        # Only process the seasons the user specified in the args
        if season_id not in seasons_to_process:
            continue

        for episode in season["episodes"]:

            episode_name = f"{season_dir_name}E{episode['id']:02}.txt"

            out_dir = Path(__file__).parent / "data" / "corpora" / season_dir_name

            speech_segments = episode["data"]["speech_segments"]

            # Walter only
            build_corpus(
                speech_segments,
                ExtractionOption.ONLY_WALTER_UNTAGGED,
                out_dir / ExtractionOption.ONLY_WALTER_UNTAGGED.value / Path(episode_name)
                )

            # All except walter
            build_corpus(
                speech_segments,
                ExtractionOption.EXCEPT_WALTER_UNTAGGED,
                out_dir / ExtractionOption.EXCEPT_WALTER_UNTAGGED.value / Path(episode_name)
                )

            # All tagged
            build_corpus(
                speech_segments,
                ExtractionOption.ALL_TAGGED,
                out_dir / ExtractionOption.ALL_TAGGED.value / Path(episode_name)
                )


            # All tagged with Walter's lines replaced
            build_corpus(
                speech_segments,
                ExtractionOption.ALL_TAGGED_WALTER_WORDS_REMOVED,
                out_dir / ExtractionOption.ALL_TAGGED_WALTER_WORDS_REMOVED.value / Path(episode_name)
                )



    #list_dict_contents(data)

if __name__ == '__main__':
    args = parse_arguments()
    main(args)




    
