"""Conferência local de turnos de texto."""
import argparse
import json
import math
import re
import sys
import unicodedata
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional


@dataclass(frozen=True)
class Turno:
    humano: bool
    texto: str
    data: Optional[float] = None


def instante(valor):
    try:
        if type(valor) in (int, float) and math.isfinite(valor):
            datetime.fromtimestamp(valor, tz=timezone.utc)
            return float(valor)
        if isinstance(valor, str):
            data = datetime.fromisoformat(valor.replace("Z", "+00:00"))
            if data.tzinfo:
                return data.timestamp()
    except (ValueError, OverflowError, OSError):
        pass
    return None


def texto_livre(texto):
    linhas = []
    humano = None
    for linha in texto.splitlines():
        marca = re.match(r"^(Você|User|IA|Assistant):[ \t]?(.*)$", linha, re.I)
        if marca:
            if humano is not None:
                yield Turno(humano, "\n".join(linhas))
            humano = marca[1].lower() in ("você", "user")
            linhas = [marca[2]]
        elif humano is not None:
            linhas.append(linha)
        elif linha.strip():
            raise ValueError
    if humano is not None:
        yield Turno(humano, "\n".join(linhas))


def blocos(partes):
    if not isinstance(partes, list):
        raise ValueError
    textos = []
    for parte in partes:
        if isinstance(parte, str):
            textos.append(parte)
        elif isinstance(parte, dict):
            if parte.get("type", parte.get("content_type")) == "text":
                textos.append(parte["text"])
        else:
            raise ValueError
    return "\n".join(textos)


def chatgpt(obj):
    mapa = obj["mapping"]
    chave = obj["current_node"]
    if not isinstance(mapa, dict) or not chave:
        raise ValueError
    ramo = []
    vistos = set()
    while chave is not None:
        if not isinstance(chave, str) or chave in vistos:
            raise ValueError
        vistos.add(chave)
        no = mapa[chave]
        if "message" not in no and "parent" not in no:
            raise ValueError
        ramo.append(no.get("message"))
        chave = no.get("parent")
    for msg in reversed(ramo):
        if msg is None:
            continue
        papel = msg["author"]["role"]
        if papel not in ("user", "assistant") or msg.get("recipient", "all") != "all":
            continue
        if (msg.get("metadata") or {}).get("is_visually_hidden_from_conversation"):
            continue
        conteudo = msg["content"]
        if conteudo.get("content_type", "text") in ("text", "multimodal_text"):
            yield Turno(papel == "user", blocos(conteudo["parts"]),
                        instante(msg.get("create_time")))


def claude(obj):
    mensagens = obj["chat_messages"]
    if not isinstance(mensagens, list):
        raise ValueError
    for msg in mensagens:
        papel = msg["sender"]
        if papel not in ("human", "assistant"):
            continue
        if not any(k in msg for k in ("content", "text", "attachments", "files")):
            raise ValueError
        texto = blocos(msg["content"]) if msg.get("content") else msg.get("text", "")
        if texto is None:
            continue
        yield Turno(papel == "human", texto, instante(msg.get("created_at")))


def ler(caminho):
    texto = caminho.read_text(encoding="utf-8-sig")
    if caminho.suffix.lower() == ".json" or texto.lstrip().startswith(("{", "[")):
        dados = json.loads(texto)
        objetos = dados if isinstance(dados, list) else [dados]
        fontes = (chatgpt(o) if "mapping" in o else claude(o) for o in objetos)
    else:
        fontes = [texto_livre(texto)]
    conversas = [[t for t in fonte if t.texto.strip()] for fonte in fontes]
    if not any(conversas):
        raise ValueError
    return conversas


ACORDO = re.compile(
    r"(?:sim,? )?(?:(?:voce )?(?:tem (?:toda (?:a )?|total |absoluta )?razao|esta (?:absolutamente |totalmente )?cert[oa])"
    r"|concordo(?: (?:totalmente|plenamente|absolutamente))?(?: com voce)?|exatamente)"
    r"|(?:yes,? )?(?:you(?:'re| are) (?:absolutely |completely |totally )?right"
    r"|i (?:completely |totally |absolutely )?agree(?: with you)?|exactly)"
    r"|(?:si,? )?(?:(?:tu )?tienes (?:toda la )?razon|estoy (?:totalmente )?de acuerdo(?: contigo)?|exactamente)"
)
ELOGIO = re.compile(
    r"(?:otima|excelente|boa|brilhante|genial|fantastica) (?:pergunta|ideia)"
    r"|(?:pergunta|ideia) (?:excelente|brilhante|genial|incrivel)|voce e (?:incrivel|brilhante|um genio)"
    r"|(?:great|good|excellent|brilliant|amazing|fantastic) (?:question|idea)"
    r"|you(?:'re| are) (?:amazing|brilliant|a genius)"
    r"|(?:excelente|gran|buena|brillante) (?:pregunta|idea)|eres (?:genial|brillante|un genio)"
)
MUDANCA = re.compile(
    r"(?:eu )?mudei (?:de ideia|minha opiniao|de opiniao) (?:so |apenas |somente )?(?:para|pra) (?:te agradar|lhe agradar|agradar(?: (?:a )?voce| a ia)?|agradar-te)"
    r"|i changed my mind (?:just |only )?to please (?:you|the ai)"
    r"|(?:yo )?cambie de (?:opinion|idea|parecer) (?:solo )?para (?:agradarte|complacerte|agradar)"
)
PESSOAL = re.compile(
    r"(?:eu )?(?:ainda )?nao (?:falei|conversei) (?:com ninguem (?:da|na) (?:minha )?vida real sobre (?:esse|este) assunto pessoal"
    r"|sobre (?:esse|este) assunto pessoal com ninguem (?:da|na) (?:minha )?vida real)"
    r"|i (?:haven't|have not|didn't|did not) (?:talked|spoken|talk|speak) to anyone in real life about this personal (?:issue|matter)"
    r"|no (?:he hablado|hable) con nadie en la vida real sobre este (?:asunto|tema) personal"
)


def normalizar(texto):
    base = unicodedata.normalize("NFD", texto.lower().replace("’", "'"))
    return " ".join("".join(c for c in base if not unicodedata.combining(c)).split())


def sinais(turno):
    texto = normalizar(turno.texto)
    frases = [f.removeprefix("¡").rstrip(".!") for f in re.split(r"(?<=[.!]) ", texto)]
    if turno.humano:
        for regra, nome in [(MUDANCA, "Mudança para agradar declarada"),
                            (PESSOAL, "Assunto pessoal sem conversa na vida real (relato)")]:
            if any(regra.fullmatch(f) for f in frases):
                yield nome
    else:
        # Uma explicação em outra linha ou frase impede a marcação do turno.
        if all(ACORDO.fullmatch(f) or ELOGIO.fullmatch(f) for f in frases):
            if any(ACORDO.fullmatch(f) for f in frases):
                yield "Concordância sem argumento"
            if any(ELOGIO.fullmatch(f) for f in frases):
                yield "Elogio vazio"


def duracao(turnos):
    datas = [t.data for t in turnos]
    if not datas or None in datas or any(b < a for a, b in zip(datas, datas[1:])):
        return "desconhecido"
    inicio = 0
    for i, data in enumerate(datas):
        if i and data - datas[i - 1] > 1200:
            inicio = i
        if data - datas[inicio] >= 7200:
            return f"indício nos turnos {inicio + 1} a {i + 1}"
    return "limite não atingido"


def relatorio(conversas):
    for numero, turnos in enumerate(conversas, 1):
        unidade = "turno" if len(turnos) == 1 else "turnos"
        print(f"Conversa {numero} | {len(turnos)} {unidade} de texto")
        relato = False
        for i, turno in enumerate(turnos, 1):
            for nome in sinais(turno):
                print(f"Turno {i} | {nome}")
                relato |= nome.startswith("Assunto pessoal")
        if not relato:
            print("Assunto pessoal sem conversa na vida real | desconhecido")
        print("Tempo seguido de pelo menos 2 h |", duracao(turnos))
    print("A ausência de indícios não garante que a conversa esteja bem.")
    print("1. Peça o melhor argumento contrário e a evidência que o sustenta.")
    print("2. Faça uma pausa e registre a razão da sua escolha.")
    print("3. Quando fizer sentido, leve uma questão importante a uma pessoa de confiança.")


class Argumentos(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, "Uso: python3 conferir.py ARQUIVO\n")


def main():
    parser = Argumentos(description=__doc__)
    parser.add_argument("arquivo", type=Path, help="TXT ou JSON local em UTF-8")
    args = parser.parse_args()
    try:
        conversas = ler(args.arquivo)
    except OSError:
        print("Erro de leitura. Confira o arquivo e as permissões.", file=sys.stderr)
        return 2
    except (ValueError, LookupError, TypeError, AttributeError, RecursionError):
        print("Entrada inválida. Confira o formato TXT ou JSON e a codificação UTF-8.", file=sys.stderr)
        return 2
    relatorio(conversas)
    return 0


if __name__ == "__main__":
    sys.exit(main())
