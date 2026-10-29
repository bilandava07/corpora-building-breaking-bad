import argparse

def parse_arguments():
    parser = argparse.ArgumentParser(
        description=(
            " Description follows.." 
        ),
        epilog=(
            #TODO:  
            "Example:\n"
            "follows..."
            ""
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )


    parser.add_argument(
        "-if",
        "--decrypted-input-file",
        required=True,
        metavar="<input_file_path>",
        help="Path to the input .json file containing the decrypted data from Serial Speakers"
    )

    parser.add_argument(
        "-s",
        "--seasons",
        type=int,
        nargs="+",
        choices=[1, 2, 3, 4, 5],
        default=[1, 2, 3, 4, 5],
        help="Seasons to include (1-5), e.g. --seasons 1 3",
    )


    parser.add_argument(
        "-pt",
        "--preserve-tags",
        action="store_true",
        default=False,
        help="Set to True to preserve the character tags in the output file"
    )


    arguments_parsed = parser.parse_args()
    return arguments_parsed

