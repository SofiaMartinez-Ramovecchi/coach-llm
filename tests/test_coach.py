"""Tests sin Ollama: RAG (BM25), chequeos ATS y lectura de la base de ofertas. Correr: python3 -m unittest -v"""
import importlib.machinery, json, os, sqlite3, tempfile, time, unittest
from pathlib import Path

TMP = tempfile.mkdtemp()
DB = Path(TMP) / "ofertas.db"
os.environ.update(COACH_OFERTAS_DB=str(DB), COACH_VAULT=str(Path(TMP) / "vault"), COACH_CVS=str(Path(TMP) / "cv"))
coach = importlib.machinery.SourceFileLoader("coach", str(Path(__file__).parents[1] / "coach")).load_module()


def base_falsa():
    c = sqlite3.connect(DB)
    c.execute("create table if not exists oferta (id text, titulo text, empresa text, nivel int, publicada int, req text, des text, resumen text)")
    c.execute("create table if not exists postulacion (id text, etapa int, enviado text)")
    ahora = int(time.time())
    for i, (tit, req) in enumerate([("SysAdmin Linux Jr", ["Linux", "Bash", "Docker"]), ("Linux SysAdmin", ["Linux", "Ansible"]),
                                     ("Soporte IT N2", ["Active Directory", "Microsoft 365"]), ("Senior SRE", ["Kubernetes"])]):
        c.execute("insert into oferta values (?,?,?,?,?,?,?,?)", (str(i), tit, "ACME", 4 if "Senior" in tit else 2, ahora, json.dumps(req), "[]", "[]"))
    c.executemany("insert into postulacion values (?,?,?)", [("a", 1, "2026-01-01"), ("b", 2, "2026-01-02"), ("c", 3, "2026-01-03")])
    c.commit()


class TestRAG(unittest.TestCase):
    def test_tokens_saca_vacias_y_minusculas(self):
        self.assertEqual(coach.tokens("El Servidor de Linux y el DNS"), ["servidor", "linux", "dns"])

    def test_trozos_respeta_largo(self):
        texto = "\n\n".join(f"# Título {i}\n" + "palabra " * 60 for i in range(10))
        partes = coach.trozos(texto, n=500)
        self.assertGreater(len(partes), 3)
        self.assertTrue(all(len(p) < 1100 for p in partes))

    def test_bm25_ordena_por_relevancia(self):
        idx = coach.Indice([("a", "kubernetes pod crashloopbackoff logs"), ("b", "active directory gpo usuarios"),
                            ("c", "kubernetes deployment service")])
        self.assertEqual(idx.buscar("pod en crashloopbackoff", k=1)[0][0], "a")
        self.assertEqual(idx.buscar("gpo", k=3), [("b", "active directory gpo usuarios")])

    def test_bm25_filtra_por_prefijo(self):
        idx = coach.Indice([("preguntas/x", "linux"), ("notas/y", "linux")])
        self.assertEqual([f for f, _ in idx.buscar("linux", prefijo="notas/")], ["notas/y"])


class TestDatos(unittest.TestCase):
    @classmethod
    def setUpClass(cls): base_falsa()

    def test_ofertas_excluye_senior(self):
        self.assertNotIn("Senior SRE", [o["titulo"] for o in coach.ofertas()])

    def test_ofertas_filtra_por_area(self):
        self.assertEqual([o["titulo"] for o in coach.ofertas(area="soporte")], ["Soporte IT N2"])

    def test_demanda_cuenta_requisitos(self):
        self.assertEqual(coach.demanda("sysadmin")[0], ("Linux", 2))

    def test_embudo(self):
        e = coach.embudo()
        self.assertEqual((e["enviados"], e["contactos"], e["tecnicas"], e["ofertas"]), (3, 2, 1, 0))

    def test_cobertura_ats_usa_sinonimos_y_literal(self):
        tiene, falta = coach.cobertura_ats("Administré servidores Linux con Bash.", "sysadmin")
        self.assertEqual({t for t, _ in tiene}, {"Linux", "Bash"})
        self.assertIn("Docker", {t for t, _ in falta})


class TestEntrevista(unittest.TestCase):
    def test_banco_lee_vinetas_sin_pistas(self):
        qs = coach.banco("recruiter")
        self.assertIn("Contame de vos en 2 minutos.", qs)
        self.assertTrue(all(not q.endswith(")") for q in qs))

    def test_hay_banco_para_cada_area(self):
        for a in coach.AREAS:
            self.assertTrue(coach.banco(a), a)

    def test_puntaje_de(self):
        self.assertEqual(coach.puntaje_de("Puntaje: 3/5 · Nivel: Junior"), 3)
        self.assertEqual(coach.puntaje_de("**Puntaje:** 4 / 5"), 4)
        self.assertIsNone(coach.puntaje_de("sin nota"))


class TestFormatoCV(unittest.TestCase):
    def test_cv_completo_sin_avisos_graves(self):
        cv = ("Ana — ana@mail.com — linkedin.com/in/ana — github.com/ana\nExperiencia\nAutomaticé el backup de 12 servidores.\n"
              "Habilidades\nLinux\nEducación\nUTN\n" + "detalle " * 300)
        self.assertEqual(coach.chequeo_formato(cv), [])

    def test_cv_pobre_marca_faltantes(self):
        avisos = " ".join(coach.chequeo_formato("Hola soy Ana y sé Linux"))
        for esperado in ("email", "LinkedIn", "GitHub", "Experiencia", "números", "corto"):
            self.assertIn(esperado, avisos)


if __name__ == "__main__":
    unittest.main()
