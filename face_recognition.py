from deepface import DeepFace
from students import STUDENTS
import numpy as np
import os
import cv2
from datetime import datetime
import traceback

THRESHOLD = 0.45  # Lowered to increase match tolerance (tweak as needed)
MODEL_NAME = "Facenet512"

KNOWN_DIR = os.path.join(os.path.dirname(__file__), "Known_Faces")
LOG_PATH = os.path.join(os.path.dirname(__file__), "recognition.log")

print("⚙️ Generating embeddings from Known_Faces...")
print(f"Using threshold: {THRESHOLD}")
known_embeddings = {}

def _log(msg):
    ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    line = f"[{ts}] {msg}\n"
    try:
        with open(LOG_PATH, 'a', encoding='utf-8') as f:
            f.write(line)
    except Exception:
        pass
    print(line, end='')

def _name_for_image(filename):
    # Try to match filename (without ext) to a student ID in STUDENTS
    stem = os.path.splitext(os.path.basename(filename))[0]
    for fullname, info in STUDENTS.items():
        if info.get("ID") == stem:
            return fullname
    # fallback to using the stem as the name
    return stem

if os.path.isdir(KNOWN_DIR):
    for fname in os.listdir(KNOWN_DIR):
        if not fname.lower().endswith(('.png', '.jpg', '.jpeg')):
            continue
        path = os.path.join(KNOWN_DIR, fname)
        name = _name_for_image(fname)
        try:
            # Read image and compute embeddings for original + flipped to improve robustness
            img = cv2.imread(path)
            if img is None:
                _log(f"❌ OpenCV could not read {path}")
                continue
            imgs = [img, cv2.flip(img, 1)]
            embs = []
            for im in imgs:
                rep = DeepFace.represent(im, model_name=MODEL_NAME, enforce_detection=False)
                if rep and isinstance(rep, list) and rep[0].get("embedding"):
                    emb = np.array(rep[0]["embedding"])
                    # L2 normalize
                    emb = emb / np.linalg.norm(emb)
                    embs.append(emb)

            if embs:
                embedding = np.mean(embs, axis=0)
                embedding = embedding / np.linalg.norm(embedding)
                known_embeddings[name] = embedding
                _log(f"✅ Embedded: {name}  ({fname})")
            else:
                _log(f"❌ No embedding returned for {fname})")
        except Exception as e:
            _log(f"❌ Failed to embed {fname}: {e}")
            _log(traceback.format_exc())
else:
    print(f"⚠️ Known faces folder not found: {KNOWN_DIR}")

_log("✅ Embeddings ready.")


def verify_face(frame):
    try:
        rep = DeepFace.represent(frame, model_name=MODEL_NAME, enforce_detection=False)
        embedding = None
        _log(f"DEBUG: represent() returned: {type(rep)} len={len(rep) if hasattr(rep,'__len__') else 'N/A'}")
        if rep and isinstance(rep, list) and rep[0].get("embedding"):
            embedding = np.array(rep[0]["embedding"])
            embedding = embedding / np.linalg.norm(embedding)

        if embedding is None:
            _log("⚠️ No embedding from live frame")
            return "Unknown", {}

        best_match = None
        best_similarity = -1

        for name, known_emb in known_embeddings.items():
            # known_emb and embedding are normalized, so dot product is cosine similarity
            similarity = float(np.dot(embedding, known_emb))

            if similarity > best_similarity:
                best_similarity = similarity
                if similarity > THRESHOLD:
                    best_match = name

        if best_match:
            info = STUDENTS.get(best_match, {})
            _log(f"✅ Match found: {best_match} (similarity: {best_similarity:.3f})")
            return best_match, info
        else:
            _log(f"⚠️ No match. Best score: {best_similarity:.3f} (threshold: {THRESHOLD})")
            return "Unknown", {}

    except Exception as e:
        _log(f"❌ Recognition error: {e}")
        _log(traceback.format_exc())
        return "Unknown", {}
