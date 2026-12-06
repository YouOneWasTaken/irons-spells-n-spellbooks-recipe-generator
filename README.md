Welcome to the irons spells 'n' spellbooks scroll recipe generator!

This is a tool used to generate recipe json files for minecraft datapacks to use based on information
from irons spells spell config json files.

This tool assumes you have already rebalanced the spells you want to be available for use in your modpack and
will only create recipes for spells that have a config and are not disabled in their config.

Recipe json files are generated as shapeless recipes and include 1 paper and 1 of the required ink tier to make a 
level 1 spell scroll for each config json. It also comes with 2 empty vanilla slots for you to easily add whatever
other items you want in your recipes.

To use the tool, simply copy your config files into the "spell_configs" folder in the root of this tool and then
run main.py. This will populate the "spell_recipes" folder with json files which you can copy into your 
data/recipe folder in your datapack.

I hope this tool has been useful to you, happy spellcasting!
