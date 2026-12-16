import unittest
from pathlib import Path
from rdflib import Graph, RDF, Namespace

ROOT = Path(__file__).resolve().parents[1]
AMO = Namespace('https://example.org/amo/ontology#')

class TestPortability(unittest.TestCase):
    def test_rdf_roundtrip(self):
        source = Graph().parse(ROOT/'examples'/'atom-productivity.jsonld', format='json-ld')
        target = Graph().parse(data=source.serialize(format='turtle'), format='turtle')
        self.assertEqual(set(source), set(target))

    def test_has_claim_and_scope(self):
        g = Graph().parse(ROOT/'examples'/'atom-productivity.jsonld', format='json-ld')
        atoms = list(g.subjects(RDF.type, AMO.ThoughtAtom))
        self.assertEqual(len(atoms), 2)
        for atom in atoms:
            claims = list(g.objects(atom, AMO.hasClaim))
            self.assertEqual(len(claims), 1)
            self.assertTrue(list(g.objects(claims[0], AMO.scopeNote)))

    def test_schema_parse(self):
        self.assertGreater(len(Graph().parse(ROOT/'ontology'/'amo.ttl', format='turtle')), 0)
        self.assertGreater(len(Graph().parse(ROOT/'shapes'/'amo-shapes.ttl', format='turtle')), 0)

if __name__ == '__main__':
    unittest.main()
