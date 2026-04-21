import os
import pandas as pd

from rich.console import Console

console = Console()

script_folder_path = os.path.dirname(os.path.abspath(__file__))
generated_folder_path = os.path.join(script_folder_path, '..', 'Generated')

def format_csv(capture_frame):

    located_src = []
    located_dst = []
    located_id = []


    print(capture_frame)

    for x in capture_frame.index:
        if capture_frame.loc[x, "src"] not in located_src:
            located_src.append(capture_frame.loc[x, "src"])
            capture_frame.loc[x, "src"] = str(located_src.index(capture_frame.loc[x, "src"]))
        elif capture_frame.loc[x, "src"] in located_src:
            capture_frame.loc[x, "src"] = str(located_src.index(capture_frame.loc[x, "src"]))

        if capture_frame.loc[x, "dst"] not in located_dst:
            located_dst.append(capture_frame.loc[x, "dst"])
            capture_frame.loc[x, "dst"] = str(located_dst.index(capture_frame.loc[x, "dst"]))
        elif capture_frame.loc[x, "dst"] in located_dst:
            capture_frame.loc[x, "dst"] = str(located_dst.index(capture_frame.loc[x, "dst"]))
            
    capture_frame.drop('payload', inplace=True, axis=1)
            
    print("changed to")
    print(capture_frame)

    print(f"located {len(located_src)} SRC addresses:")
    print(located_src)

    print(f"located {len(located_dst)} DST addresses:")
    print(located_dst)

    capture_frame.to_csv("./generated/formatted_capture.csv", index=False)


