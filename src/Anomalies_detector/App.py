import MLM
import Shannon_entropy

import os
import pandas as pd
from rich.console import Console

console = Console()

script_folder_path = os.path.dirname(os.path.abspath(__file__))
generated_folder_path = os.path.join(script_folder_path, '..', 'Generated')
    
if __name__ == "__main__":
    with console.status("Reading existing data...", spinner="dots"):
        try:
            data = pd.read_csv(os.path.join(generated_folder_path, 'formatted_capture.csv'))
        except FileNotFoundError:
            console.print("[red]No existing data found. Please run \n   1.CSV generator.py \n   2.CSV formatter \nfirst.")
            exit()
    
    print("[1] - Learn")
    print("[2] - Use Model")
    print("[3] - Calculate Shannon entropy")
    choice = input("Press Enter to exit")
    while choice != "":
        if choice == "1":
            MLM.learn(data)
        elif choice == "2":
            MLM.use_existing_model(data)
        elif choice == "3":
            Shannon_entropy.calculate_shannon_entropy(data)
            
        print("[1] - Learn")
        print("[2] - Use Model")
        choice = input("Press Enter to exit")
