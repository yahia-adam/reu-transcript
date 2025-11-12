#!/usr/bin/env python3
"""
Transcription et résumé de réunions audio
"""
import whisper
import ollama
import click
from pathlib import Path
from datetime import datetime


def transcrire_audio(fichier_audio: str, modele: str = "base") -> str:
    """
    Transcrit un fichier audio en texte avec Whisper.

    Modèles disponibles: tiny, base, small, medium, large
    - tiny/base: rapides mais moins précis
    - small: bon compromis
    - medium/large: plus précis mais lents
    """
    print(f"Chargement du modèle Whisper '{modele}'...")
    model = whisper.load_model(modele)

    print(f"Transcription de {fichier_audio}...")
    result = model.transcribe(fichier_audio, language="fr", verbose=False)

    return result["text"]


def resumer_texte(texte: str, modele: str = "llama3.2") -> str:
    """
    Résume le texte avec Ollama.

    Modèles recommandés: llama3.2, mistral, gemma2
    """
    print(f"Génération du résumé avec {modele}...")

    prompt = f"""Résume cette transcription de réunion de manière structurée:

TRANSCRIPTION:
{texte}

Fournis un résumé avec:
1. Points principaux discutés
2. Décisions prises
3. Actions à suivre

Sois concis et clair."""

    response = ollama.chat(
        model=modele,
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]


@click.command()
@click.argument("fichier_audio", type=click.Path(exists=True))
@click.option("--modele-whisper", default="base", help="Modèle Whisper (tiny/base/small/medium/large)")
@click.option("--modele-llm", default="llama3.2", help="Modèle Ollama pour le résumé")
@click.option("--sortie", "-o", help="Dossier de sortie (défaut: transcriptions/)")
def main(fichier_audio: str, modele_whisper: str, modele_llm: str, sortie: str):
    """
    Transcrit et résume un fichier audio de réunion.

    Exemple: python main.py reunion.mp3
    """
    try:
        # Créer le dossier de sortie
        dossier_sortie = Path(sortie) if sortie else Path("transcriptions")
        dossier_sortie.mkdir(exist_ok=True)

        # Nom de base pour les fichiers
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nom_base = Path(fichier_audio).stem
        prefixe = f"{nom_base}_{timestamp}"

        # Transcription
        transcription = transcrire_audio(fichier_audio, modele_whisper)

        # Sauvegarder la transcription complète
        fichier_transcription = dossier_sortie / f"{prefixe}_transcription.txt"
        fichier_transcription.write_text(transcription, encoding="utf-8")
        print(f"✓ Transcription sauvegardée: {fichier_transcription}")

        # Résumé
        resume = resumer_texte(transcription, modele_llm)

        # Sauvegarder le résumé
        fichier_resume = dossier_sortie / f"{prefixe}_resume.txt"
        fichier_resume.write_text(resume, encoding="utf-8")
        print(f"✓ Résumé sauvegardé: {fichier_resume}")

        print("\n" + "="*50)
        print("RÉSUMÉ:")
        print("="*50)
        print(resume)

    except Exception as e:
        print(f"Erreur: {e}")
        raise


if __name__ == "__main__":
    main()
