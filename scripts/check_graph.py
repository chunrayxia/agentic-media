"""Validate the bundled demo and show how one claim qualifies another."""
import argparse
from pathlib import Path
from rdflib import Graph, Namespace, RDF, DCTERMS
from rdflib.compare import isomorphic
from pyshacl import validate

ROOT = Path(__file__).resolve().parents[1]
AMO = Namespace('https://example.org/amo/ontology#')


def example():
    return Graph().parse(ROOT / 'examples/atom-productivity.jsonld', format='json-ld')


def check(graph):
    return validate(graph, shacl_graph=Graph().parse(ROOT / 'shapes/amo-shapes.ttl'),
                    ont_graph=Graph().parse(ROOT / 'ontology/amo.ttl'), meta_shacl=True)


def qualifications(graph):
    return list(graph.query((ROOT / 'queries/qualifications.rq').read_text(encoding='utf8')))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', action='store_true', help='Regenerate the Turtle example')
    args = parser.parse_args()
    graph = example()
    ok, _, report = check(graph)
    print(report)
    if not ok:
        raise SystemExit(1)
    atoms = set(graph.subjects(RDF.type, AMO.ThoughtAtom))
    identifiers = {graph.value(atom, DCTERMS.identifier) for atom in atoms}
    if not atoms or len(identifiers) != len(atoms):
        raise SystemExit('Expected atoms with distinct identifiers')
    output = ROOT / 'examples/atom-productivity.ttl'
    if args.export:
        graph.serialize(destination=output, format='turtle')
    if not isomorphic(graph, Graph().parse(output, format='turtle')):
        raise SystemExit('Turtle differs from JSON-LD. Review changes before using --export.')
    print(f'{len(atoms)} atoms, {len(graph)} triples. JSON-LD and Turtle agree.')
    rows = qualifications(graph)
    if not rows:
        raise SystemExit('Expected a qualification in the example')
    for row in rows:
        print(*row, sep='\n')
