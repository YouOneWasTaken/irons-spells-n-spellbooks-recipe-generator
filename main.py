from pathlib import Path

def main():
    
    root_directory = Path(__file__).resolve().parent
    config_directory = root_directory / "spell_configs"
    recipe_directory = root_directory / "spell_recipes"


    for json_file in config_directory.glob("*.json"):
        
            print(json_file.stem)



    


if __name__ == "__main__":
    main()
