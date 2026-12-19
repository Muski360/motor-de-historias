"""Valida uma faixa contínua de cenas em segundos, sem dependências externas."""
import json
import sys
from decimal import Decimal
from pathlib import Path


def numero(valor, campo):
    if not isinstance(valor, Decimal) or not valor.is_finite():
        raise ValueError(f"{campo} precisa de um número finito em segundos")
    return valor


def conferir(dados):
    if not isinstance(dados, dict):
        raise ValueError("Informe alvo e cenas em um objeto JSON")
    alvo = numero(dados.get("alvo"), "alvo")
    cenas = dados.get("cenas")
    if alvo <= 0 or not isinstance(cenas, list) or not cenas:
        raise ValueError("Use duração positiva e ao menos uma cena")
    ids = set()
    cursor = Decimal(0)
    erros = []
    for n, cena in enumerate(cenas, 1):
        if not isinstance(cena, dict) or not isinstance(cena.get("id"), str) or not cena["id"].strip():
            raise ValueError(f"ID ausente ou inválido na cena {n}")
        nome = cena["id"].strip()
        if nome in ids:
            erros.append(f"{nome} tem ID repetido")
        ids.add(nome)
        inicio = numero(cena.get("inicio"), f"{nome} início")
        fim = numero(cena.get("fim"), f"{nome} fim")
        if inicio < 0 or fim <= inicio:
            erros.append(f"{nome} tem intervalo inválido")
        if inicio != cursor:
            causa = "lacuna" if inicio > cursor else "sobreposição"
            erros.append(f"{nome} tem {causa} de {abs(inicio-cursor)} s")
        if fim > alvo:
            erros.append(f"{nome} ultrapassa o alvo em {fim-alvo} s")
        cursor = fim
    if cursor != alvo:
        erros.append(f"Fim em {cursor} s, alvo de {alvo} s")
    return erros


def main():
    if len(sys.argv) != 2:
        print("Uso: python tempo.py montagem.json")
        return 1
    try:
        dados = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"),
                           parse_float=Decimal, parse_int=Decimal)
        erros = conferir(dados)
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f"Erro: {exc}")
        return 1
    if erros:
        print("\n".join(erros))
        return 1
    print(f"OK: {len(dados['cenas'])} cenas, {dados['alvo']} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
