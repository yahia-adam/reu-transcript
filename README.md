# Transcription et Résumé de Réunions

Outil automatisé pour transcrire et résumer des enregistrements audio/vidéo de réunions longues (2-3h). 100% local, gratuit, privé.

## Fonctionnalités

- **Transcription automatique** avec Whisper (OpenAI open-source)
  - Support audio : MP3, WAV, M4A, FLAC, OGG
  - Support vidéo : MP4, AVI, MOV, MKV, WebM
  - Optimisé pour le français
  - Fonctionne en local (CPU/GPU)

- **Résumés structurés** avec Ollama
  - Modèle Mistral Nemo optimisé pour le français
  - Points principaux, décisions, actions à suivre
  - Identification des responsables

- **Confidentialité totale**
  - Aucune donnée envoyée sur internet
  - Tous les traitements en local
  - Vos réunions restent privées

## Installation

### Prérequis
- Python 3.12+
- ffmpeg (pour traitement audio/vidéo)

```bash
# Installer ffmpeg (Ubuntu/Debian)
sudo apt install ffmpeg

# Installer ffmpeg (macOS)
brew install ffmpeg
```

### 1. Installer Ollama
```bash
# Sur Linux/Mac
curl -fsSL https://ollama.com/install.sh | sh

# Télécharger le modèle (optimisé français, ~7GB)
ollama pull mistral-nemo
```

### 2. Installer les dépendances Python
```bash
uv sync
```

## Utilisation

### Usage basique
```bash
# Avec uv run (recommandé)
uv run python main.py reunion.mp4

# Ou avec environnement activé
source .venv/bin/activate
python main.py reunion.mp4
```

### Options avancées
```bash
# Modèle Whisper plus précis (recommandé pour production)
uv run python main.py reunion.mp4 --modele-whisper small

# Changer le modèle de résumé
uv run python main.py reunion.mp4 --modele-llm qwen2.5:14b

# Spécifier le dossier de sortie
uv run python main.py reunion.mp4 -o mes_transcriptions/
```

## Modèles disponibles

### Whisper (transcription)

| Modèle | Taille | Vitesse | Précision | Usage recommandé |
|--------|--------|---------|-----------|------------------|
| `tiny` | ~40MB | Très rapide | Faible | Tests rapides |
| `base` | **~140MB** | **Rapide** | **Correcte** | **Usage général (défaut)** |
| `small` | ~460MB | Moyen | Bonne | Production (français) |
| `medium` | ~1.5GB | Lent | Très bonne | Haute qualité |
| `large` | ~3GB | Très lent | Excellente | Qualité maximale |

### Ollama (résumé)

| Modèle | Taille | Qualité FR | Contexte | Description |
|--------|--------|------------|----------|-------------|
| `mistral-nemo` | **~7GB** | **Excellente** | **128k** | **Par défaut, optimisé français** |
| `qwen2.5:14b` | ~9GB | Très bonne | 128k | Très performant, multilingue |
| `llama3.1:8b` | ~4.7GB | Bonne | 128k | Alternative légère |

## Formats supportés

### Audio
MP3, WAV, M4A, FLAC, OGG, OPUS, AAC

### Vidéo
MP4, AVI, MOV, MKV, WebM, FLV

*Le script extrait automatiquement l'audio des fichiers vidéo*

## Structure de sortie

Le script crée un dossier `transcriptions/` contenant :

```
transcriptions/
├── reunion-equipe_20251112_150230_transcription.txt
└── reunion-equipe_20251112_150230_resume.txt
```

- **`*_transcription.txt`** : Transcription complète mot à mot
- **`*_resume.txt`** : Résumé structuré avec points clés, décisions et actions

## Performance

### Temps de traitement estimés (réunion 2h)

| Configuration | Transcription | Résumé | Total |
|---------------|---------------|--------|-------|
| CPU + base | ~45 min | ~3 min | ~48 min |
| CPU + small | ~90 min | ~3 min | ~93 min |
| GPU + base | ~8 min | ~1 min | ~9 min |
| GPU + small | ~15 min | ~1 min | ~16 min |

*Temps approximatifs, varient selon le matériel*

## Dépannage

### Erreur "No module named 'whisper'"
```bash
uv sync
```

### Erreur Ollama "model not found"
```bash
ollama pull mistral-nemo
```

### Problème de mémoire
Utilisez un modèle plus petit :
```bash
uv run python main.py reunion.mp4 --modele-whisper tiny --modele-llm llama3.1:8b
```

## Licence

MIT
