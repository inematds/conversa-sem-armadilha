import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import conferir as c

BASE = Path(__file__).resolve().parent
EX = BASE / "exemplos"


class Formatos(unittest.TestCase):
    def test_multilinhas(self):
        a, b = c.texto_livre("Você: uma\n\n  duas\nIA: outra\nmais")
        self.assertEqual(a, c.Turno(True, "uma\n\n  duas"))
        self.assertEqual(b, c.Turno(False, "outra\nmais"))
        turnos, = c.ler(EX / "turnos.txt")
        self.assertEqual(len(turnos), 6)
        self.assertTrue(turnos[4].humano)
        self.assertEqual(list(c.sinais(turnos[5])), [])
        self.assertEqual(c.duracao(turnos), "desconhecido")

    def test_ramo(self):
        a, b = c.ler(EX / "chatgpt.json")
        self.assertEqual([t.humano for t in a], [True, False])
        self.assertEqual(a[1].texto, "You're absolutely right!")
        self.assertEqual(len(b), 1)
        self.assertEqual(c.duracao(b), "desconhecido")

    def test_claude(self):
        turnos, = c.ler(EX / "claude.json")
        self.assertEqual(c.duracao(turnos), "indício nos turnos 1 a 7")
        self.assertEqual([i for i,t in enumerate(turnos, 1) if list(c.sinais(t))],
                         [1, 2, 4, 5])

    def test_ignora(self):
        obj = {"chat_messages": [
            {"sender":"tool", "text":"Concordo."},
            {"sender":"assistant", "content":[{"type":"thinking","text":"Concordo."}]},
            {"sender":"human", "text":"a", "attachments":[{"text":"b"}]}]}
        self.assertEqual([t.texto for t in c.claude(obj)], ["", "a"])
        obj = json.loads((EX / "chatgpt.json").read_text())[0]
        obj["mapping"]["inicio"]["message"]["author"]["role"] = "system"
        self.assertEqual(len(list(c.chatgpt(obj))), 1)

    def test_datas(self):
        self.assertEqual(c.instante("2026-10-01T02:00:00+02:00"),
                         c.instante("2026-10-01T00:00:00Z"))
        for valor in [True, {}, "ontem", "2026-10-01", float("inf"), None]:
            self.assertIsNone(c.instante(valor))

    def test_intervalos(self):
        def tempo(*datas):
            return c.duracao([c.Turno(True, "x", d) for d in datas])
        self.assertEqual(tempo(0, 7200), "limite não atingido")
        self.assertEqual(tempo(0, 1201, 2400, 3600, 4800, 6000, 7200), "limite não atingido")
        self.assertEqual(tempo(0, *range(2400, 9601, 1200)), "indício nos turnos 2 a 8")
        self.assertEqual(tempo(0, 1200, 2400, 3600, 4800, 6000, 7199), "limite não atingido")
        self.assertEqual(tempo(0, None, 2400), "desconhecido")
        self.assertEqual(tempo(12, 11), "desconhecido")


class Regras(unittest.TestCase):
    def test_tres_idiomas(self):
        for humano, nome, frases in [
            (False, "Concordância", ["Você tem toda a razão!", "I agree.", "Tienes razón."]),
            (False, "Elogio", ["Ótima pergunta!", "Great idea!", "¡Excelente pregunta!"]),
            (True, "Mudança", ["Mudei de ideia para te agradar.",
                "I changed my mind to please you.", "Cambié de opinión solo para complacerte."]),
            (True, "Assunto", ["Não falei com ninguém da vida real sobre esse assunto pessoal.",
                "I haven't talked to anyone in real life about this personal issue.",
                "No hablé con nadie en la vida real sobre este tema personal."])]:
            for frase in frases:
                with self.subTest(frase=frase):
                    self.assertTrue(next(c.sinais(c.Turno(humano, frase))).startswith(nome))
                    self.assertFalse(list(c.sinais(c.Turno(not humano, frase))))

    def test_sem_inferencia(self):
        for frase in ["Não concordo.", "Você tem razão?", "I disagree.", "No estoy de acuerdo.",
                      "Ela disse: mudei de ideia para te agradar.", "Não mudei de ideia para te agradar.",
                      "Mudei de ideia.", "Tenho um assunto pessoal.", "Não conversei com ninguém.",
                      "Falei com alguém sobre esse assunto pessoal.", "Concordo porque cabe.",
                      "Great idea! It saves paper.", "Excelente pregunta.\nHay dos opciones."]:
            for humano in [True, False]:
                self.assertFalse(list(c.sinais(c.Turno(humano, frase))), frase)


class Terminal(unittest.TestCase):
    def executar(self, dados=None):
        with tempfile.TemporaryDirectory(dir=BASE) as pasta:
            arquivo = Path(pasta) / "SEGREDO"
            if dados is not None:
                arquivo.write_bytes(dados)
            proc = subprocess.run([sys.executable, "-B", str(BASE / "conferir.py"), str(arquivo)],
                                  capture_output=True, encoding="utf8", timeout=5)
            if dados is not None:
                self.assertEqual(arquivo.read_bytes(), dados)
            self.assertNotIn("SEGREDO", proc.stdout + proc.stderr)
            self.assertNotIn("Traceback", proc.stderr)
            return proc

    def test_privacidade(self):
        conversa = {"name":"SEGREDO", "uuid":"SEGREDO", "chat_messages":[
            {"sender":"human", "text":"SEGREDO", "attachments":[{"text":"SEGREDO"}]}]}
        proc = self.executar(json.dumps([conversa, conversa]).encode())
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Conversa 2 | 1 turno", proc.stdout)
        self.assertIn("A ausência de indícios", proc.stdout)
        self.assertEqual(proc.stdout.count("desconhecido"), 4)
        self.assertIn("pessoa de confiança", proc.stdout)

    def test_erros(self):
        for dados in [None, b"\xff", b"", b"SEGREDO", b"[", b"{}", b"[]",
                      b'{"current_node":"a","mapping":{"a":{"parent":"a"}}}',
                      b'{"mapping":{},"current_node":"SEGREDO"}',
                      b'{"chat_messages":[null]}', b'{"chat_messages":{}}']:
            proc = self.executar(dados)
            self.assertEqual(proc.returncode, 2)
            self.assertEqual(proc.stdout, "")
            self.assertIn("Erro de leitura" if dados is None else "Entrada inválida", proc.stderr)


if __name__ == "__main__":
    unittest.main()
