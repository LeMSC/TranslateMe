# README Translator

[Read in French](#traducteur-de-readme)

This Python script allows automatic translation of README files while preserving code blocks. It uses Google Translate via the `deep_translator` library to perform the translation, while avoiding translating the content of code blocks marked with triple backticks.

## Features

- Automatic text translation using Google Translate
- Preservation of code blocks (```) during translation
- Flexible configuration via JSON file
- UTF-8 encoding support for files

## Prerequisites

- Python 3.6 or higher
- `deep_translator` library: `pip install deep_translator`

## Installation

1. Clone or download this repository.
2. Install dependencies:
   ```
   pip install deep_translator
   ```
3. Ensure the `config.json` file is present in the same directory as the script.

## Configuration

The `config.json` file contains the following parameters:

- `source_lang`: Source language (e.g., "fr" for French)
- `target_lang`: Target language (e.g., "en" for English)
- `input_file`: Path to the input file (e.g., "README_FR.md")
- `output_file`: Path to the output file (e.g., "README_EN.md")
- `code_block_pattern`: Regular expression to identify code blocks (default: "```(bash|cfg|text|ini)([\\s\\S]*?)```")

Example `config.json`:
```json
{
    "code_block_pattern": "```(bash|cfg|text|ini)([\\s\\S]*?)```",
    "input_file": "README_FR.md",
    "output_file": "README_EN.md",
    "source_lang": "fr",
    "target_lang": "en"
}
```

## Usage

1. Modify the `config.json` file as needed.
2. Place your source README file in the directory (default: `README_FR.md`).
3. Run the script:
   ```
   python translate_readme.py
   ```
4. The translated file will be created at the location specified in `output_file`.

## Example

Suppose you have a `README_FR.md` file in French with text and code blocks. After configuration and execution, a `README_EN.md` file will be generated with the text translated to English, but the code blocks will remain unchanged.

## Notes

- Ensure that input and output files use UTF-8 encoding.
- The script temporarily replaces code blocks with markers to prevent their translation.
- In case of network errors or Google Translate quota issues, check your internet connection.

---

# Traducteur de README

[Read in English](#readme-translator)

Ce script Python permet de traduire automatiquement des fichiers README en préservant les blocs de code. Il utilise Google Translate via la bibliothèque `deep_translator` pour effectuer la traduction, tout en évitant de traduire le contenu des blocs de code marqués avec des triples backticks.

## Fonctionnalités

- Traduction automatique de texte en utilisant Google Translate
- Préservation des blocs de code (```) pendant la traduction
- Configuration flexible via un fichier JSON
- Support de l'encodage UTF-8 pour les fichiers

## Prérequis

- Python 3.6 ou supérieur
- Bibliothèque `deep_translator` : `pip install deep_translator`

## Installation

1. Clonez ou téléchargez ce dépôt.
2. Installez les dépendances :
   ```
   pip install deep_translator
   ```
3. Assurez-vous que le fichier `config.json` est présent dans le même répertoire que le script.

## Configuration

Le fichier `config.json` contient les paramètres suivants :

- `source_lang` : Langue source (ex: "fr" pour français)
- `target_lang` : Langue cible (ex: "en" pour anglais)
- `input_file` : Chemin du fichier d'entrée (ex: "README_FR.md")
- `output_file` : Chemin du fichier de sortie (ex: "README_EN.md")
- `code_block_pattern` : Expression régulière pour identifier les blocs de code (par défaut : "```(bash|cfg|text|ini)([\\s\\S]*?)```")

Exemple de `config.json` :
```json
{
    "code_block_pattern": "```(bash|cfg|text|ini)([\\s\\S]*?)```",
    "input_file": "README_FR.md",
    "output_file": "README_EN.md",
    "source_lang": "fr",
    "target_lang": "en"
}
```

## Utilisation

1. Modifiez le fichier `config.json` selon vos besoins.
2. Placez votre fichier README source dans le répertoire (par défaut : `README_FR.md`).
3. Exécutez le script :
   ```
   python translate_readme.py
   ```
4. Le fichier traduit sera créé à l'emplacement spécifié dans `output_file`.

## Exemple

Supposons que vous ayez un fichier `README_FR.md` en français avec du texte et des blocs de code. Après configuration et exécution, un fichier `README_EN.md` sera généré avec le texte traduit en anglais, mais les blocs de code resteront inchangés.

## Remarques

- Assurez-vous que les fichiers d'entrée et de sortie ont l'encodage UTF-8.
- Le script remplace temporairement les blocs de code par des marqueurs pour éviter leur traduction.
- En cas d'erreur de réseau ou de quota Google Translate, vérifiez votre connexion internet.