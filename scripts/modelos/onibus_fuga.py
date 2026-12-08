"""ÔNIBUS DA FUGA: o ônibus remendado do Seu Bento pronto, com as 4 rodas no chão (variação do `onibus_remendado`, que é a versão
em construção, sobre cavaletes). Mesmo modelo, mesmas peças `obr_*`; frente −Y, rodas em z = 0.
Uso: blender -b --factory-startup --python scripts/modelos/onibus_fuga.py"""
import os
VARIANTE = "fuga"
__file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "onibus_remendado.py")
exec(open(__file__, encoding="utf-8").read())
