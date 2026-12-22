import os
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import httpx

app = FastAPI(title="RAP.AI", version="1.0.0")

class GenerateRequest(BaseModel):
    theme: str = Field(default="", max_length=1200)
    length: int = Field(default=16, ge=8, le=32)
    mood: str = "Froid et incisif"
    density: str = "Élevée"
    delivery: str = "Rapide et découpé"
    include: str = Field(default="", max_length=500)
    avoid: str = Field(default="", max_length=500)

@app.post("/api/generate")
async def generate(req: GenerateRequest):
    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    if not api_key:
        raise HTTPException(status_code=503, detail="Clé API non configurée sur le serveur")
    system = """Tu es RAP.AI, un auteur de rap francophone spécialisé dans l'écriture technique originale.
Écris des paroles inédites, naturelles à rapper à voix haute. Priorités : familles de rimes multisyllabiques,
rimes internes, assonances, allitérations maîtrisées, variations de longueur et cohérence sémantique.
Évite les rimes forcées, les clichés, les répétitions inutiles et les formulations artificielles.
Ne copie ni ne reproduis le style exact d'un artiste vivant. Tu peux utiliser des caractéristiques générales
de genres ou d'époques. Retourne uniquement les paroles, une mesure par ligne, sans commentaire."""
    user = f"""Écris {req.length} mesures de rap.
Sujet : {req.theme or 'ambition, identité et détermination'}.
Ambiance : {req.mood}.
Densité des rimes : {req.density}.
Débit : {req.delivery}.
Mots/expressions à intégrer naturellement : {req.include or 'aucun imposé'}.
À éviter : {req.avoid or 'clichés et rimes faciles'}.
Construis des schémas de rimes cohérents sur plusieurs mesures, sans sacrifier le sens ni la fluidité."""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                f"{base_url}/chat/completions",
                headers={"Authorization": f"Bearer {api_key}"},
                json={"model": model, "messages":[{"role":"system","content":system},{"role":"user","content":user}],
                      "temperature":0.92}
            )
        response.raise_for_status()
        data = response.json()
        text = data["choices"][0]["message"]["content"].strip()
        return {"text": text}
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=502, detail=f"Le fournisseur IA a répondu avec le statut {e.response.status_code}")
    except Exception:
        raise HTTPException(status_code=502, detail="Impossible de joindre le moteur IA. Vérifie la configuration du serveur.")

app.mount("/", StaticFiles(directory="static", html=True), name="static")
