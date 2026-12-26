#!/usr/bin/env python3
"""Confere se a memoria de um projeto esta inteira e salva.

Uso: python3 conferir_estado.py [raiz_do_projeto]
Sai com codigo 0 se nao ha pendencia, 1 se ha. Nao altera nada.
"""
import hashlib
import os
import subprocess
import sys

raiz = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
pendencias = []


def git(*args):
    r = subprocess.run(["git", "-C", raiz, *args], capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


print(f"Projeto: {raiz}\n")

# 1. Arquivos da memoria
print("Arquivos da memoria:")
estado = None
for nome in ("docs/PROXIMA_SESSAO.md", "PROXIMA_SESSAO.md", "docs/ESTADO.md", "ESTADO.md"):
    if os.path.isfile(os.path.join(raiz, nome)):
        estado = nome
        break
for rotulo, nome in (("instrucoes", "CLAUDE.md"), ("decisoes", "DECISOES.md"), ("estado", estado)):
    if nome and os.path.isfile(os.path.join(raiz, nome)):
        print(f"  ok      {rotulo}: {nome}")
    else:
        print(f"  FALTA   {rotulo}: {nome or 'docs/PROXIMA_SESSAO.md'}")
        pendencias.append(f"falta o arquivo de {rotulo}")

# 2. Travas de padroes aprovados (arquivos *.sha256 no formato do sha256sum)
print("\nTravas de padroes aprovados:")
travas = []
for pasta, subpastas, arquivos in os.walk(raiz):
    subpastas[:] = [s for s in subpastas if s not in (".git", "node_modules")]
    travas += [os.path.join(pasta, a) for a in arquivos if a.endswith(".sha256")]
if not travas:
    print("  nenhuma trava encontrada")
for trava in sorted(travas):
    base = os.path.dirname(trava)
    falhas = []
    for linha in open(trava, encoding="utf-8"):
        partes = linha.strip().split(None, 1)
        if len(partes) != 2:
            continue
        esperado, nome = partes[0], partes[1].lstrip("*")
        caminho = os.path.join(base, nome)
        if not os.path.isfile(caminho):
            falhas.append(f"{nome} (sumiu)")
        elif hashlib.sha256(open(caminho, "rb").read()).hexdigest() != esperado:
            falhas.append(f"{nome} (alterado)")
    rel = os.path.relpath(trava, raiz)
    if falhas:
        print(f"  FALHOU  {rel}: " + ", ".join(falhas))
        pendencias.append(f"padrao aprovado alterado: {rel}")
    else:
        print(f"  ok      {rel}")

# 3. Git: mudancas sem salvar e commits sem enviar
print("\nSalvamento:")
codigo, _ = git("rev-parse", "--is-inside-work-tree")
if codigo != 0:
    print("  AVISO   nao e um repositorio git: o estado so existe nesta maquina")
    pendencias.append("sem repositorio git")
else:
    _, mudancas = git("status", "--porcelain")
    if mudancas:
        n = len(mudancas.splitlines())
        print(f"  PENDENTE {n} arquivo(s) com mudanca sem commit")
        pendencias.append("mudancas sem commit")
    else:
        print("  ok      nada sem commit")
    codigo, _ = git("rev-parse", "--abbrev-ref", "@{u}")
    if codigo != 0:
        print("  AVISO   o ramo atual nao tem destino remoto")
        pendencias.append("ramo sem remoto")
    else:
        git("fetch", "--quiet")
        _, frente = git("rev-list", "--count", "@{u}..HEAD")
        _, atras = git("rev-list", "--count", "HEAD..@{u}")
        if frente != "0":
            print(f"  PENDENTE {frente} commit(s) sem enviar (push)")
            pendencias.append("commits sem push")
        else:
            print("  ok      tudo enviado")
        if atras != "0":
            print(f"  AVISO   o remoto tem {atras} commit(s) que esta copia nao tem (pull)")
            pendencias.append("copia desatualizada")

print("\nResultado: " + ("SEM PENDENCIAS" if not pendencias else "PENDENCIAS: " + "; ".join(pendencias)))
sys.exit(1 if pendencias else 0)
