from pathlib import Path
import json
from constants import CONFIG_DIRECTORY, RECIPE_DIRECTORY, INK_START, INK_END

def main():
    
    


    for json_file in CONFIG_DIRECTORY.glob("*.json"):

        ink_type = "common"

        contents = json_file.read_text()
        if '"irons_spellbooks:enabled": false' in contents:
            continue
        if '"irons_spellbooks:min_rarity":' in contents:
            contents_lines = contents.split()
            ink_type = contents_lines[contents_lines.index('"irons_spellbooks:min_rarity":') + 1]
            ink_type = ink_type.removesuffix(',')
            ink_type = ink_type.strip('"')
            
        file_to_write = RECIPE_DIRECTORY / json_file.name

        ink_name = INK_START + ink_type + INK_END
        spell_id = "irons_spellbooks:" + json_file.stem

        final_json = {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [
              {
                "item": "minecraft:paper"
              },
              {
                "item": "minecraft:"
              },
              {
                "item": "minecraft:"
              },
              {
                "item": ink_name
              }
            ],
            "result": {
                "id": "irons_spellbooks:scroll",
                "count": 1,
                "components": {
                    "irons_spellbooks:spell_container": {
                        "spellWheel": False,
                        "mustEquip": False,
                        "maxSpells": 1,
                        "data": [
                          {
                            "locked": True,
                            "index": 0,
                            "id": spell_id,
                            "level": 1
                          }
                        ]
                    }
                }
            }
        }




        

        
        file_to_write.write_text(json.dumps(final_json))
            



    


if __name__ == "__main__":
    main()
