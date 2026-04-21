import CSV_generator
import CSV_formatter

import os
import pandas as pd
from rich.console import Console

console = Console()

script_folder_path = os.path.dirname(os.path.abspath(__file__))
generated_folder_path = os.path.join(script_folder_path, '..', 'Generated')

def no_captures():
    console.print("[red]No existing capture found. Run full process? (Y/n)")
    run_full_process = input().lower() == 'y'
    if not run_full_process:
        console.print("[cyan]Exiting...")
        exit()
    
def unformatted_capture(unformatted_capture_df):
    console.print("[magenta]Existing but unformatted capture found. Which steps would you like to run? \n" +
                          "[1] CSV generator + CSV formatter \n " + 
                          "[2] CSV formatter only \n " +
                          "Press Enter to run full process.")
    choice = input("Press Enter to exit")
    while choice != "":
        if choice == "1":
            CSV_generator.generate_csv()
            CSV_formatter.format_csv
        elif choice == "2":
            os.system('python ../CSV_Handler/CSV_formatter.py')
        else:
            console.print("[red]Invalid choice. Please choose 1 or 2.")
        
        console.print("[1] - CSV generator + CSV formatter")
        console.print("[2] - CSV formatter only")
        choice = input("Press Enter to exit")
def formatted_capture(formatted_capture_df):
    console.print("[green]Existing formatted capture found. Which steps would you like to run? \n " + 
                      "[1] CSV generator + CSV formatter \n " +
                      "[2] CSV formatter only \n " +
                      "Press Enter to run full process.")

if __name__ == "__main__":
    with console.status("Looking for existing capture..."):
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
    
    choice = input("Press Enter to exit")
    # while choice != "":
    #     if choice == "1":
            
    #     elif choice == "2":
            
    #     elif choice == "3":

            
        # print("[1] - Learn")
        # print("[2] - Use Model")
        # choice = input("Press Enter to exit")
    