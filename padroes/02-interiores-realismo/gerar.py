#!/usr/bin/env python3
"""Padrão 02 (Padrão 01 com os estudos de realismo). Monta o pedido (texto fixo + dados do cômodo) e gera a imagem no ChatGPT, pelo Codex.

  python3 gerar.py comodo.json                          só mostra o pedido
  python3 gerar.py comodo.json foto.jpg pasta_de_saida  gera a imagem

Não editar os textos fixos: mudança de padrão vira um padrão novo, em outra pasta.
"""
import json, pathlib, shutil, subprocess, sys

AQUI = pathlib.Path(__file__).resolve().parent


def montar(dados):
    luzes = json.loads((AQUI / "luz.json").read_text())
    texto = (AQUI / "pedido-fixo.txt").read_text()
    campos = {k: dados[k] for k in ("fixos", "arrumacao", "objetos", "realismo")}
    campos["luz"] = luzes.get(dados["luz"], dados["luz"])
    for nome, valor in campos.items():
        assert texto.count("{" + nome + "}") == 1, nome
        texto = texto.replace("{" + nome + "}", valor)
    return texto


def gerar(pedido, foto, saida):
    saida = pathlib.Path(saida).resolve()
    if (saida / "foto.png").exists():
        sys.exit(f"Já existe imagem em {saida}. Use outra pasta: imagem pronta não é sobrescrita.")
    saida.mkdir(parents=True, exist_ok=True)
    base = saida / ("base" + pathlib.Path(foto).suffix)
    shutil.copy(foto, base)
    (saida / "pedido.txt").write_text(pedido)
    for _ in range(2):  # às vezes o Codex encerra sem gerar; tenta mais uma vez
        with open(saida / "run.log", "w") as log:
            try:
                subprocess.run(["codex", "exec", "--skip-git-repo-check", "-s", "workspace-write", "-C", str(saida), "-i", str(base), "-"],
                               input=pedido, text=True, stdout=log, stderr=log, timeout=400)
            except subprocess.TimeoutExpired:
                pass
        if (saida / "foto.png").exists():
            return print("pronto:", saida / "foto.png")
    sys.exit(f"Sem imagem. Veja {saida / 'run.log'}")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 4):
        sys.exit(__doc__)
    pedido = montar(json.loads(pathlib.Path(sys.argv[1]).read_text()))
    gerar(pedido, *sys.argv[2:]) if len(sys.argv) == 4 else print(pedido, end="")
