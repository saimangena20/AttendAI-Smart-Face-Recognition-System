from deepface import DeepFace
import numpy as np
import os

known_dir = os.path.join(os.path.dirname(__file__), 'Known_Faces')
files = [f for f in os.listdir(known_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

if not files:
    raise SystemExit(f'No image files found in {known_dir}')

KNOWN = os.path.join(known_dir, files[0])
print('Testing known image:', KNOWN)
try:
    rep = DeepFace.represent(img_path=KNOWN, model_name='Facenet512', enforce_detection=False)
    emb = np.array(rep[0]['embedding'])
    print('Embedding length:', emb.shape)
    print('Embedding norm:', np.linalg.norm(emb))
    print('First 8 values:', emb[:8].tolist())
except Exception as e:
    print('ERROR while embedding known image:', e)
    import traceback
    traceback.print_exc()
