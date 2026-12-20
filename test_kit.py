import runpy
import subprocess
import tempfile
import unittest
from pathlib import Path

from kit import git

RAIZ = Path(__file__).resolve().parent
EX = RAIZ / "exemplos"
MAPA = EX / "mapa.yaml"
DEMO = EX / "demo.yaml"


class Kit(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.d = Path(temp.name)
        self.linha = self.d / "linha"
        self.quadro = self.d / "quadro"

    def rodar(self, programa, *args, codigo=0, entrada=""):
        r = subprocess.run([RAIZ / programa, *args], cwd=self.d, text=True,
                           input=entrada, capture_output=True, timeout=15)
        self.assertEqual(r.returncode, codigo, r.stderr + r.stdout)
        if codigo == 2:
            self.assertTrue(r.stderr)
            self.assertNotIn("Traceback", r.stderr)
            self.assertFalse(r.stdout)
        return r.stdout

    def yaml(self, dados):
        arquivo = self.d / "entrada.yaml"
        arquivo.write_text(dados, encoding="utf-8")
        return arquivo

    def test_idempotencia(self):
        saida = self.rodar("materializar", self.d)
        self.assertEqual(saida, self.rodar("materializar", self.d))
        for p in (self.linha, self.quadro):
            self.assertEqual(git(p, "rev-list", "--count", "HEAD"), b"1\n")
            self.assertEqual((p / "LICENSE").read_bytes(), (RAIZ / "LICENSE").read_bytes())

    def test_destino_ocupado(self):
        self.linha.mkdir()
        self.rodar("materializar", self.d, codigo=2)
        self.assertFalse(list(self.linha.iterdir()))

    def test_matriz_snapshot(self):
        self.rodar("materializar", self.d)
        tamanho = sum(p.stat().st_size for p in self.linha.iterdir() if p.is_file())
        (self.linha / "resumo.py").unlink()
        (self.linha / "test_extra.py").write_text("raise Exception")
        git(self.linha, "add", "-A")
        s = self.rodar("comparar-repos", MAPA, self.linha, self.quadro)
        self.assertIn(f"2 arquivos | {tamanho} bytes", s)
        self.assertIn(git(self.linha, "rev-parse", "HEAD").decode().strip(), s)
        self.assertIn("resumo\t'resumo.py'\t—", s)
        self.assertIn("testes\t—\t'test_listagem.py'", s)
        self.assertIn("leitura\t—\t—", s)
        self.assertIn("conferência humana", s)
        self.assertNotIn("extra", s)

    def test_globs_sem_executar(self):
        git(self.d, "init", "--template=")
        p = self.d / "src" / "tests"
        p.mkdir(parents=True)
        (p / "a b.py").write_text("open('executou', 'w').close()")
        git(self.d, "add", "src")
        git(self.d, "commit", "-m", "teste")
        mapa = self.yaml('modulos: {raiz: ["*.py"], fundo: [x, "src/**/? b.py"]}')
        s = self.rodar("comparar-repos", mapa, self.d)
        self.assertIn("raiz\t—", s)
        self.assertIn("fundo\t'src/tests/a b.py'", s)
        self.assertIn("Testes candidatos (1", s)
        self.assertFalse((self.d / "executou").exists())

    def test_git_invalido(self):
        self.rodar("comparar-repos", MAPA, self.d, codigo=2)
        git(self.d, "init", "--template=")
        self.rodar("comparar-repos", MAPA, self.d, codigo=2)
        self.rodar("comparar-repos", MAPA, self.d, self.d, codigo=2)

    def test_mapas_invalidos(self):
        self.rodar("materializar", self.d)
        for dado in ["", "[]", "modulos: {}", "modulos: {a: x}", "modulos: {a: []}",
                     "modulos: {a: [x], a: [y]}", "modulos: {a: [../x]}",
                     "modulos: {a: [false]}", "modulos: {a: [/tmp]}",
                     "modulos: {a: ['[abc']}", "modulos: {a: [x], b: [2]}"]:
            with self.subTest(dado=dado):
                self.rodar("comparar-repos", self.yaml(dado), self.linha, codigo=2)

    def test_checklist_inerte(self):
        arquivo = self.yaml('passos: [{id: "1", acao: "touch executou", esperado: nada}]')
        s = self.rodar("ensaio-demo", arquivo)
        self.assertIn("[pendente] 1", s)
        self.assertFalse((self.d / "executou").exists())

    def test_registros(self):
        s = self.rodar("ensaio-demo", DEMO, "--registro", EX / "registro.yaml")
        self.assertIn("OK declarados: 3", s)
        s = self.rodar("ensaio-demo", DEMO, "--registro", EX / "falha.yaml", codigo=1)
        self.assertIn("Pendentes: 2 | Falhas: 1", s)
        r = self.yaml("registros: [{id: vazio, autor: humano, status: ok, evidencia: zero}]")
        s = self.rodar("ensaio-demo", DEMO, "--registro", r, codigo=3)
        self.assertIn("humano: zero", s)

    def test_registros_invalidos(self):
        item = "{id: nomes, autor: agente, status: ok, evidencia: nomes}"
        for valor in [item + "," + item, item.replace("nomes", "outro"),
                      item.replace("ok", "talvez"), item.replace("agente", "bot"),
                      item.replace("evidencia: nomes", "evidencia: ' '"), "{}", ""]:
            self.rodar("ensaio-demo", DEMO, "--registro",
                       self.yaml(f"registros: [{valor}]"), codigo=2)

    def test_passos_invalidos(self):
        item = "{id: a, acao: ler, esperado: zero}"
        for valor in ["[", "[]", "x", f"[{item},{item}]", "[{id: a}]",
                      "[{id: ../x, acao: ler, esperado: zero}]",
                      "!!python/object/apply:os.system ['touch executou']"]:
            self.rodar("ensaio-demo", self.yaml("passos: " + valor), codigo=2)
        self.assertFalse((self.d / "executou").exists())

    def test_relatorio(self):
        dados = "\n[X] Já fiz\n[ ] Café\n[x] Outra\n"
        self.assertEqual(self.rodar("relatorio", entrada=dados),
                         "Total: 3 | Concluídas: 2 | Pendentes: 1\n")
        self.assertEqual(self.rodar("relatorio", "--formato", "quadro", entrada=dados),
                         "Em aberto (1 de 3)\n- Café\n")
        self.assertEqual(self.rodar("relatorio", "--formato", "quadro"), "Em aberto (0 de 0)\n")
        self.rodar("relatorio", entrada="[x] certo\n[ ] ", codigo=2)
        self.rodar("relatorio", "--formato", "outro", codigo=2)

    def test_interfaces(self):
        gerar = runpy.run_path(str(RAIZ / "relatorio"))["gerar"]
        self.assertEqual(gerar(["A"], lambda n, p: p, leitor=lambda itens: [(False, itens[0])]), ["A"])
