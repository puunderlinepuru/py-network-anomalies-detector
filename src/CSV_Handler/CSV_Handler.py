import CSV_generator
import CSV_formatter

import os
import pandas as pd
from enum import Enum
from rich.console import Console

console = Console()

script_folder_path = os.path.dirname(os.path.abspath(__file__))
generated_folder_path = os.path.join(script_folder_path, '..', 'Generated')

class Stages(Enum):
    NO_CAPTURES = 1
    UNFORMATTED_CAPTURE = 2
    FORMATTED_CAPTURE = 3

def no_captures():
    choice = console.input("[red]No existing capture found. Run full process? (Y/n)")
    run_full_process = choice.lower() == 'y'
    if not run_full_process:
        console.print("[cyan]Exiting...")
        exit()
    else:
        CSV_generator.do_its_thing()
        unformatted_capture_df = pd.read_csv(os.path.join(generated_folder_path, 'capture.csv'))
        CSV_formatter.format_csv(unformatted_capture_df)
        exit()
    
def unformatted_capture(unformatted_capture_df):
    choice = console.input("[magenta]Existing but unformatted capture found. Which steps would you like to run? \n" +
                          "[1] CSV generator + CSV formatter \n " + 
                          "[2] CSV formatter only \n " +
                          "Press Enter to run full process. \n - ")
    while choice != "":
        if choice == "1":
            CSV_generator.do_its_thing()
            unformatted_capture_df = pd.read_csv(os.path.join(generated_folder_path, 'capture.csv'))
            CSV_formatter.format_csv(unformatted_capture_df)
            exit()
        elif choice == "2":
            unformatted_capture_df = pd.read_csv(os.path.join(generated_folder_path, 'capture.csv'))
            CSV_formatter.format_csv(unformatted_capture_df)
            exit()
        else:
            console.print("[red]Invalid choice. Please choose 1 or 2.")
        
        
def formatted_capture(formatted_capture_df):
    choice = console.input("[green]Existing formatted capture found. Which steps would you like to run? \n " + 
                      "[1] CSV generator + CSV formatter \n " +
                      "[2] CSV formatter only \n " +
                      "Press Enter to run full process.")
    while choice != "":
        if choice == "1":
            CSV_generator.do_its_thing()
            unformatted_capture_df = pd.read_csv(os.path.join(generated_folder_path, 'capture.csv'))
            CSV_formatter.format_csv(unformatted_capture_df)
            exit()
        elif choice == "2":
            unformatted_capture_df = pd.read_csv(os.path.join(generated_folder_path, 'capture.csv'))
            CSV_formatter.format_csv(unformatted_capture_df)
            exit()
        else:
            console.print("[red]Invalid choice. Please choose 1 or 2.")

if __name__ == "__main__":
    console.status("Looking for existing capture...")
    try:
        formatted_capture_df = pd.read_csv(os.path.join(generated_folder_path, 'formatted_capture.csv'))
    except FileNotFoundError:
        try:
            unformatted_capture_df = pd.read_csv(os.path.join(generated_folder_path, 'capture.csv'))
        except FileNotFoundError:
            no_captures()
        else:
            unformatted_capture(unformatted_capture_df)
    else:
        formatted_capture(formatted_capture_df)
    