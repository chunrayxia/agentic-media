import unittest
from rdflib import Graph, Namespace, PROV, RDF
from rdflib.compare import isomorphic
from scripts.check_graph import AMO, example, check, qualifications

ID = Namespace('https://example.org/amo/id/')


class Demo(unittest.TestCase):
    def setUp(self):
        self.g = example()

    def test_round_trip(self):
        valid, _, report = check(self.g)
        self.assertTrue(valid, report)
        graph = self.g
        for fmt in ('turtle', 'json-ld'):
            graph = Graph().parse(data=graph.serialize(format=fmt), format=fmt)
            self.assertTrue(isomorphic(self.g, graph))

    def test_direction(self):
        rows = qualifications(self.g)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0].claim, self.g.value(ID['claim/C027'], AMO.claimText))
        self.assertEqual(rows[0].qualification, self.g.value(ID['claim/C028'], AMO.claimText))

    def test_second_claim(self):
        self.g.add((ID['atom/A027'], AMO.hasClaim, ID['claim/C028']))
        self.assertFalse(check(self.g)[0])

    def test_missing_fields(self):
        for subject, field in [('claim/C027', PROV.wasDerivedFrom), ('claim/C027', AMO.scopeNote),
                               ('relation/R001', AMO.relationJustification), ('atom/A027', AMO.hasClaim)]:
            with self.subTest(field=field):
                graph = example()
                graph.remove((ID[subject], field, None))
                self.assertFalse(check(graph)[0])

    def test_demo_status(self):
        atoms = set(self.g.subjects(RDF.type, AMO.ThoughtAtom))
        self.assertEqual(atoms, {ID['atom/A027'], ID['atom/A028']})
        for atom in atoms:
            self.assertEqual(set(self.g.objects(atom, AMO.reviewStatus)), {AMO.Draft})
