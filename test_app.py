# Cyberstorm007 | github.com/Cyberstorm007
import unittest
from scout import discover


class Discovery(unittest.TestCase):
    def test_example(self):
        with open("example.html") as f:
            items = discover("example.org", [f.read()])
        self.assertEqual([i["value"] for i in items], ["/contact", "hello@example.org", "sales@example.org"])

    def test_ignore(self):
        page = "<script>info@example.org</script> joe@example.org x.sales@example.org sales@example.org.invalid"
        self.assertEqual(discover("example.org", [page]), [])

    def test_provenance(self):
        hits = discover("example.org", ["HELLO@example.org", "hello@example.org"])
        self.assertEqual(hits[0]["sources"], [1, 2])

    def test_suppress(self):
        for entry in ["info@example.org", "example.org"]:
            self.assertFalse(discover("example.org", ["info@example.org"], [entry]))

    def test_external(self):
        self.assertFalse(discover("example.org", ['<a href="//elsewhere.org/contact">Contact</a>']))

    def test_domain(self):
        with self.assertRaises(ValueError):
            discover("https://example.org", [])


class AdditionalCoverage(unittest.TestCase):
    def test_locale(self):
        page = '<a href="/pt-BR/support?private=1">help</a>'
        self.assertEqual(discover("example.org", [page])[0]["value"], "/pt-BR/support")
        self.assertFalse(discover("example.org", [page], ["/pt-br/support"]))

    def test_other_host(self):
        self.assertFalse(discover("example.org", ['<a href="//elsewhere.org/en/contact">']))
