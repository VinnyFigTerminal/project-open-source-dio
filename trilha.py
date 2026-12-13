"""Gera um cronograma de estudos a partir de uma lista de aulas."""

import argparse
from datetime import date, timedelta
from pathlib import Path


def ler_aulas(texto):
    """Lê linhas no formato minutos; título, preservando a ordem."""
    aulas = []
    for numero, linha in enumerate(texto.splitlines(), 1):
        if not linha.strip() or linha.lstrip().startswith("#"):
            continue
        tempo, _, titulo = linha.partition(";")
        try:
            minutos = int(tempo)
        except ValueError:
            minutos = 0
        if minutos <= 0 or not titulo.strip():
            raise ValueError(f"Linha {numero} inválida. Use minutos; título.")
        aulas.append((minutos, titulo.strip()))
    if not aulas:
        raise ValueError("Inclua pelo menos uma aula.")
    return aulas


def planejar(aulas, inicio, limite, dias_uteis=False):
    """Retorna sessões de estudo, dividindo aulas ao atingir o limite."""
    if limite <= 0:
        raise ValueError("O limite diário deve ser positivo.")
    dia = inicio
    sessoes = {}
    livre = limite
    for duracao, titulo in aulas:
        if duracao <= 0:
            raise ValueError("A duração deve ser positiva.")
        feito = 0
        while feito < duracao:
            if livre == 0:
                dia += timedelta(days=1)
                livre = limite
            if dias_uteis and dia.weekday() >= 5:
                dia += timedelta(days=7 - dia.weekday())
            bloco = min(livre, duracao - feito)
            sessoes.setdefault(dia, []).append((titulo, feito, feito + bloco, duracao))
            feito += bloco
            livre -= bloco
    return sessoes


def markdown(sessoes):
    total = sum(fim - inicio for blocos in sessoes.values()
                for _, inicio, fim, _ in blocos)
    linhas = ["# Minha trilha de estudos", "",
              f"**{total} minutos** em {len(sessoes)} dia(s) de estudo."]
    for dia, blocos in sessoes.items():
        minutos = sum(fim - inicio for _, inicio, fim, _ in blocos)
        linhas.extend(["", f"## {dia:%d/%m/%Y} · {minutos} min", ""])
        for titulo, inicio, fim, duracao in blocos:
            trecho = f"min {inicio} a {fim} de {duracao}" if fim - inicio < duracao else f"{duracao} min"
            linhas.append(f"- [ ] {titulo} ({trecho})")
    return "\n".join(linhas) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", type=Path, help="Lista de aulas em UTF-8")
    parser.add_argument("--inicio", type=date.fromisoformat, default=date.today(),
                        help="Data inicial em AAAA-MM-DD (padrão: hoje)")
    parser.add_argument("--minutos", type=int, default=45, help="Minutos por dia")
    parser.add_argument("--dias-uteis", action="store_true", help="Pular fins de semana")
    parser.add_argument("--saida", type=Path, help="Novo arquivo Markdown")
    args = parser.parse_args()
    try:
        aulas = ler_aulas(args.arquivo.read_text(encoding="utf-8-sig"))
        plano = planejar(aulas, args.inicio, args.minutos, args.dias_uteis)
        resultado = markdown(plano)
        if args.saida:
            with args.saida.open("x", encoding="utf-8") as arquivo:
                arquivo.write(resultado)
        else:
            print(resultado, end="")
    except FileExistsError:
        parser.error("O arquivo de saída já existe. Escolha outro nome.")
    except (OSError, ValueError, OverflowError) as erro:
        parser.error(str(erro))


if __name__ == "__main__":
    main()
