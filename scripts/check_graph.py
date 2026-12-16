"""Validate the bundled demo and show how one claim qualifies another."""
from pathlib import Path
from rdflib import Graph, Namespace
from pyshacl import validate

ROOT = Path(__file__).resolve().parents[1]
AMO = Namespace('https://example.org/amo/')


def example():
    return Graph().parse(ROOT / 'examples/atom-productivity.jsonld', format='json-ld')


def check(graph):
    return validate(graph, shacl_graph=Graph().parse(ROOT / 'shapes/amo-shapes.ttl'),
                    ont_graph=Graph().parse(ROOT / 'ontology/amo.ttl'), meta_shacl=True)


def qualifications(graph):
    return list(graph.query((ROOT / 'queries/qualifications.rq').read_text(encoding='utf8')))


if __name__ == '__main__':
    graph = example()
    ok, _, report = check(graph)
    print(report)
    if not ok:
        raise SystemExit(1)
    rows = qualifications(graph)
    if not rows:
        raise SystemExit('Expected a qualification in the example')
    for row in rows:
        print(*row, sep='\n')
