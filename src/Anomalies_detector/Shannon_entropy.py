from math import log2
from collections import Counter
import yaml
from rich.console import Console

console = Console()


def write_to_yml(file_path, data):
    """Write dictionary data to a YAML file."""
    with open(file_path, 'w') as file:
        yaml.dump(data, file)
        
def read_yml(file_path):
    """Load a YAML file and return a dictionary."""
    with open(file_path, 'r') as file:
        data = yaml.safe_load(file)
    return data

def shannon_entropy(data):
    """Calculate the Shannon entropy of a list."""
    # Create a frequency dictionary
    freq_dict = Counter(data)

    # Total number of elements in the list
    total_elements = len(data)

    # Calculate the probability of each element and sum up their contributions to the entropy
    entropy = 0
    for count in freq_dict.values():
        prob = count / total_elements
        entropy -= prob * log2(prob)

    return entropy

def calculate_shannon_entropy(data):
    shannon_entropy_values = {}
    for column in data.columns:
        shannon_entropy_value = shannon_entropy(data[column])
        shannon_entropy_values[column] = shannon_entropy_value
        print(f"Shannon entropy of {column}: {shannon_entropy_value}")
    print("[1] - Compare")
    print("[2] - Save")
    choice = input("Choose: ")
    
    if choice == "1":
        existing_shannon_entropy_values = read_yml("shannon_entropy.yml").get("shannon_entropy_values", {})
        # print("Existing Shannon entropy values: ", existing_shannon_entropy_values)
        # print("type: ", type(existing_shannon_entropy_values))
        if compare_dicts(shannon_entropy_values, existing_shannon_entropy_values):
            console.print("The Shannon entropy values are the same as the existing ones.")
        save_shannon_entropy_bool = input("Do you want to save(update) the Shannon entropy values? (Y/n)" )
        if save_shannon_entropy_bool.upper() == "Y" or save_shannon_entropy_bool == "":
            write_to_yml("shannon_entropy.yml", {"shannon_entropy_values": shannon_entropy_values})
        
    elif choice == "2":
        write_to_yml("shannon_entropy.yml", {"shannon_entropy_values": shannon_entropy_values})
        
def compare_dicts(dict1, dict2):
    """Compare two dictionaries for equality."""
    if len(dict1) != len(dict2):
        console.print("[red]Lengths of dictionaries are different and can't be compared.")
        return False
    for i in range(len(dict1)):
        key1 = list(dict1.keys())[i]
        comparing = f"Comparing '{key1}' {dict2[key1]} -> {dict1[key1]}."
        if dict1[key1] != dict2[key1]:
            comparing += "[red] Mismatch"
        console.print(comparing)
            
    if dict1 == dict2:
        return True
    else:
        return False