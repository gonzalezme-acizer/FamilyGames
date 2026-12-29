#!/usr/bin/env python3
"""Genera los audios de instrucciones en public/audio/instructions/*.m4a usando Google Gemini TTS.

Uso:
  export GEMINI_API_KEY="tu_clave"
  python3 scripts/generate_tts.py
"""

from __future__ import annotations

import base64
import json
import os
import subprocess
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "public" / "audio" / "instructions"
API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
MODEL = "gemini-2.5-flash-preview-tts"
VOICE = "Aoede"  # Voces disponibles: Kore, Puck, Charon, Aoede, Fenrir, Leda

INSTRUCTIONS = {
    "just_sing": (
        "En Just Sing aparece en la pantalla un fragmento breve de una canción. "
        "Todos los celulares participan en tres etapas: primero el título, después el intérprete "
        "y finalmente la época. El equipo con más aciertos pasa al desafío final para cantar la canción."
    ),
    "incognito": (
        "En Personaje Incógnito se revela una pista nueva cada seis segundos, hasta veinte pistas. "
        "Quien crea saber quién es toca el pulsador rojo y escribe el nombre. "
        "Cuanto antes acierten, más puntos suma su equipo."
    ),
    "bomba": (
        "En Alerta Bomba el portador tiene quince segundos para arriesgar la respuesta, pedir una pista "
        "o usar un poder de pasar, devolver o pausar cinco segundos. "
        "Si el reloj llega a cero en sus manos, gana el equipo rival."
    ),
    "tabu": (
        "En La Palabra Prohibida, un jugador se sienta de espaldas a la tele. "
        "Su equipo ve la palabra secreta y cuatro palabras prohibidas que no puede decir. "
        "Tienen que lograr que la adivine antes de que termine el tiempo."
    ),
    "cinco_segundos": (
        "En Dilo en Cinco Segundos, la tele muestra una consigna rápida y un reloj de cinco segundos. "
        "El participante de turno debe nombrar las tres cosas en voz alta antes de que suene la chicharra."
    ),
}


def synthesize(text: str, out_m4a: Path):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"
    payload = {
        "contents": [{"parts": [{"text": f"Leé estas reglas de un juego familiar con tono cálido, alegre y claro en español rioplatense:\n{text}"}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}},
            },
        },
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = json.loads(resp.read())
    part = data["candidates"][0]["content"]["parts"][0]["inlineData"]
    raw_pcm = base64.b64decode(part["data"])
    with tempfile.NamedTemporaryFile(suffix=".pcm", delete=False) as tmp:
        tmp.write(raw_pcm)
        pcm_path = Path(tmp.name)
    try:
        subprocess.run(
            ["ffmpeg", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(pcm_path), "-c:a", "aac", "-b:a", "96k", str(out_m4a)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    finally:
        pcm_path.unlink(missing_ok=True)


def main():
    if not API_KEY:
        raise SystemExit("Configurá GEMINI_API_KEY antes de ejecutar este script.")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for game_id, text in INSTRUCTIONS.items():
        target = OUT_DIR / f"{game_id}.m4a"
        print(f"Generando {target.name}...")
        synthesize(text, target)
    print("Listo: todos los audios fueron generados en public/audio/instructions/")


if __name__ == "__main__":
    main()
