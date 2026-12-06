from pathlib import Path
import json
from constants import CONFIG_DIRECTORY, RECIPE_DIRECTORY, INK_START, INK_END, PAPER

def main():
    
    


    for json_file in CONFIG_DIRECTORY.glob("*.json"):
        
            print(json_file.stem)
            file_to_write = RECIPE_DIRECTORY / json_file.name
            file_to_write.write_text("Copium")
            



    


if __name__ == "__main__":
    main()
