"""Reprovado: apaga o rascunho do asset (só dentro das pastas de rascunho).
Uso: python3 scripts/descartar.py <nome>"""
import os, sys, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
nome = sys.argv[1]
assert nome and "/" not in nome and "\\" not in nome and ".." not in nome, "nome inválido"
alvos = [os.path.join(ROOT, "biblioteca", "rascunho", nome), os.path.join(ROOT, "scripts", "rascunho", nome + ".py"),
         os.path.join(ROOT, "referencias", nome)]
for p in alvos:
    if os.path.isdir(p):
        shutil.rmtree(p); print("[descartar] apagado", p)
    elif os.path.isfile(p):
        os.remove(p); print("[descartar] apagado", p)
