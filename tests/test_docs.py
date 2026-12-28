import sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import check_docs


class DocsTest(unittest.TestCase):
    def test_enlaces_relativos(self):
        self.assertEqual(check_docs.broken(), [])

    def test_archivos_comunitarios(self):
        raiz = check_docs.ROOT
        for nombre in ["LICENSE", "LICENSE-CONTENT.md", "CONTRIBUTING.md", "SECURITY.md",
                       "CODE_OF_CONDUCT.md", "SUPPORT.md", "ROADMAP.md", "CITATION.cff", "INSTALL.md"]:
            self.assertTrue((raiz / nombre).exists(), nombre)


if __name__ == "__main__":
    unittest.main()
