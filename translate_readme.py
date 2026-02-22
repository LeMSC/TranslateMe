import re
import json
import os
from deep_translator import GoogleTranslator

# Charger la configuration depuis le fichier externe
# Load configuration from external file
config_path = os.path.join(os.path.dirname(__file__), "config.json")
with open(config_path, "r", encoding="utf-8") as config_file:
    config = json.load(config_file)

# Initialiser le traducteur Google avec les langues source et cible depuis la config
# Initialize Google translator with source and target languages from config
translator = GoogleTranslator(source=config['source_lang'], target=config['target_lang'])

# Lire le contenu du fichier d'entrée
# Read the content of the input file
with open(config['input_file'], "r", encoding="utf-8") as f:
    content = f.read()

# Regex pour identifier les blocs de code (qui ne doivent pas être traduits)
# Regex to identify code blocks (which should not be translated)
code_block_pattern = re.compile(config['code_block_pattern'], re.MULTILINE)
code_blocks = []

# Fonction pour stocker les blocs de code et les remplacer par des marqueurs temporaires
# Function to store code blocks and replace them with temporary markers
def store_block(match):
    code_blocks.append(match.group(0))
    return f"__CODEBLOCK_{len(code_blocks)-1}__"

# Remplacer les blocs de code par des marqueurs dans le contenu
# Replace code blocks with markers in the content
tmp = code_block_pattern.sub(store_block, content)

# Traduire le contenu modifié (sans les blocs de code)
# Translate the modified content (without code blocks)
translated = translator.translate(tmp)

# Réinjecter les blocs de code originaux à leur place
# Re-inject the original code blocks in their place
for idx, block in enumerate(code_blocks):
    translated = translated.replace(f"__CODEBLOCK_{idx}__", block)

# Écrire le contenu traduit dans le fichier de sortie
# Write the translated content to the output file
with open(config['output_file'], "w", encoding="utf-8") as f:
    f.write(translated)  

