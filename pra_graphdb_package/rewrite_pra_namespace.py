#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

DEFAULT_ROOT = 'https://data.example.com'
DEFAULTS = {
    'ontology_prefix': 'https://data.example.com/def/pra#',
    'ontology_iri': 'https://data.example.com/def/pra',
    'data_iri': 'https://data.example.com/def/pra/data',
    'instance_prefix': 'https://data.example.com/id/pra/',
    'shape_prefix': 'https://data.example.com/shapes/pra#',
    'shape_iri': 'https://data.example.com/shapes/pra',
    'graph_base': 'https://data.example.com/graph/pra/',
    'ontology_graph': 'https://data.example.com/graph/pra/ontology',
    'data_graph': 'https://data.example.com/graph/pra/data',
}

PACKAGE_FILES = [
    'pra_graphdb_core.ttl',
    'pra_graphdb_instances.ttl',
    'pra_graphdb_combined.ttl',
    'pra_graphdb_shapes.ttl',
    'pra_graphdb_bundle.trig',
    'pra_graphdb_queries.rq',
    'pra_graphdb_README.md',
]

def build_values(root: str) -> dict[str, str]:
    root = root.rstrip('/')
    return {
        'ontology_prefix': f'{root}/def/pra#',
        'ontology_iri': f'{root}/def/pra',
        'data_iri': f'{root}/def/pra/data',
        'instance_prefix': f'{root}/id/pra/',
        'shape_prefix': f'{root}/shapes/pra#',
        'shape_iri': f'{root}/shapes/pra',
        'graph_base': f'{root}/graph/pra/',
        'ontology_graph': f'{root}/graph/pra/ontology',
        'data_graph': f'{root}/graph/pra/data',
    }

def rewrite_text(text: str, values: dict[str, str]) -> str:
    replacements = [
        (DEFAULTS['ontology_graph'], values['ontology_graph']),
        (DEFAULTS['data_graph'], values['data_graph']),
        (DEFAULTS['graph_base'], values['graph_base']),
        (DEFAULTS['shape_prefix'], values['shape_prefix']),
        (DEFAULTS['shape_iri'], values['shape_iri']),
        (DEFAULTS['instance_prefix'], values['instance_prefix']),
        (DEFAULTS['ontology_prefix'], values['ontology_prefix']),
        (DEFAULTS['data_iri'], values['data_iri']),
        (DEFAULTS['ontology_iri'], values['ontology_iri']),
        (DEFAULT_ROOT, values['ontology_iri'].split('/def/pra')[0]),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    return text

def main() -> None:
    parser = argparse.ArgumentParser(description='Rewrite PRA GraphDB package namespaces.')
    parser.add_argument('--root', required=True, help='Root namespace, for example https://data.mybank.nl')
    parser.add_argument('--indir', default='.', help='Directory containing the generated PRA package files')
    parser.add_argument('--outdir', required=True, help='Directory for rewritten files')
    args = parser.parse_args()

    values = build_values(args.root)
    indir = Path(args.indir)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    for name in PACKAGE_FILES:
        src = indir / name
        if not src.exists():
            continue
        dst = outdir / name
        dst.write_text(rewrite_text(src.read_text(encoding='utf-8'), values), encoding='utf-8')

    print(f'Rewritten package written to {outdir}')

if __name__ == '__main__':
    main()
