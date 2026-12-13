#!/usr/bin/env python3
"""Erzeugt data/woerter.txt und data/vektoren.bin aus den Word2Vec-10K-Daten des Embedding Projectors.
Aufruf: python3 daten_erzeugen.py   (lädt die Originaldateien von GitHub)"""
import pathlib, urllib.request
import numpy as np

B = "https://raw.githubusercontent.com/tensorflow/embedding-projector-standalone/master/oss_data/"
HIER = pathlib.Path(__file__).resolve().parent
ziel = HIER / "data"; ziel.mkdir(parents=True, exist_ok=True)
lab = urllib.request.urlopen(B + "word2vec_10000_200d_labels.tsv").read().decode().split("\n")[1:]
lab = [l.split("\t")[0] for l in lab if l]
V = np.frombuffer(urllib.request.urlopen(B + "word2vec_10000_200d_tensors.bytes").read(), dtype="<f4").reshape(-1, 200)
X = V - V.mean(0); X /= np.linalg.norm(X, axis=1, keepdims=True)          # wie «Sphereize data»
np.round(X * 32767).astype("<i2").tofile(ziel / "vektoren.bin")
(ziel / "woerter.txt").write_text("\n".join(lab))
i = lab.index
print("captain–man:", round(float(1 - X[i("captain")] @ X[i("man")]), 3), "(Projector zeigt 0.725)")
