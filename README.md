# Transcription de Réunions

Outil simple pour transcrire et résumer des enregistrements de réunions (2-3h).

## Installation

### 1. Installer Ollama
```bash
# Sur Linux/Mac
curl -fsSL https://ollama.com/install.sh | sh

# Télécharger le modéle
ollama pull llama3.2
```

### 2. Installer les dépendances Python
```bash
uv sync
```

## Utilisation

### Basique
```bash
python main.py reunion.mp3
```

### Avec options
```bash
# Utiliser un modéle Whisper plus précis
python main.py reunion.mp3 --modele-whisper small

# Changer le modéle LLM
python main.py reunion.mp3 --modele-llm mistral

# Changer le dossier de sortie
python main.py reunion.mp3 -o mes_transcriptions/
```

## Modéles

### Whisper (transcription)
- `tiny` - Le plus rapide, moins précis
- `base` - **Par défaut**, bon compromis
- `small` - Plus précis, recommandé pour du franéais
- `medium` - Trés précis, plus lent
- `large` - Le meilleur, trés lent

### Ollama (résumé)
- `llama3.2` - **Par défaut**, rapide et efficace
- `mistral` - Alternative de qualité
- `gemma2` - Bon compromis vitesse/qualité

## Formats audio supportés

MP3, WAV, M4A, FLAC, etc. (tous les formats supportés par ffmpeg)

## Sortie

Le script crée un dossier `transcriptions/` contenant:
- `*_transcription.txt` - Transcription compléte
- `*_resume.txt` - Résumé structuré
