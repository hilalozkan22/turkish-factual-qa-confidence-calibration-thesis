#!/usr/bin/env python3
"""Offline integrity verification; does NOT fact-check external URL content."""
import csv, hashlib, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SPLIT=ROOT/'data/splits/monitoring_v005'
DATA=ROOT/'data/validated_dataset_v046.jsonl'

def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
 return h.hexdigest()

def read_ids(name):
 with (SPLIT/name).open(encoding='utf-8-sig',newline='') as f:
  r=csv.DictReader(f)
  assert r.fieldnames==['question_id'],(name,r.fieldnames)
  return [x['question_id'].strip() for x in r]

def main():
 ch=json.loads((ROOT/'release_checksums.json').read_text(encoding='utf-8'))
 for rel,expected in ch['sha256'].items():
  p=ROOT/rel
  assert p.exists(),f'Missing {rel}'
  assert sha(p)==expected,f'SHA-256 mismatch: {rel}'
 print('PASS: release file checksums')
 m=json.loads((SPLIT/'evaluation_split_manifest_v4.json').read_text(encoding='utf-8'))
 assert m['n_questions_total']==7584
 assert m['split_role']=='development_monitoring_not_final_holdout'
 test=read_ids('test_question_ids.csv')
 dev=read_ids('clean_development_question_ids.csv')
 excluded=read_ids('model_selection_excluded_question_ids.csv')
 expected=[('test_question_ids',test,1685),('clean_development_question_ids',dev,5869),('model_selection_excluded_question_ids',excluded,30)]
 for field,ids,n in expected:
  assert ids==m[field],f'{field} differs from original manifest'
  assert len(ids)==n and len(set(ids))==n,field
 assert not(set(test)&set(dev))
 assert not(set(test)&set(excluded))
 assert not(set(dev)&set(excluded))
 print('PASS: split counts, order, membership and disjointness')
 records=[json.loads(line) for line in DATA.open(encoding='utf-8') if line.strip()]
 assert len(records)==7584,len(records)
 ids=[d['question_id'] for d in records]
 assert len(set(ids))==7584
 assert set(ids)==set(test)|set(dev)|set(excluded)
 assert all(d.get('question') and d.get('reference_answer') for d in records)
 assert all(d.get('verification_status')=='verified' for d in records)
 assert all(d.get('validation_decision')=='ACCEPT' for d in records)
 assert all(str(d.get('source_reference') or '').startswith(('http://','https://')) for d in records)
 print('PASS: dataset records, source URL presence, 3-way split coverage')
 assignments={}
 with (SPLIT/'split_assignments.csv').open(encoding='utf-8-sig',newline='') as f:
  for d in csv.DictReader(f):
   assert d['question_id'] not in assignments
   assignments[d['question_id']]=d['split']
 assert len(assignments)==7584
 assert all(assignments[q]=='monitoring_test' for q in test)
 assert all(assignments[q]=='clean_development' for q in dev)
 assert all(assignments[q]=='model_selection_excluded' for q in excluded)
 print('PASS: split assignment map')
 print('ALL CHECKS PASS — structural only; reference URLs were not fact-checked')

if __name__=='__main__':
 try:main()
 except (AssertionError,FileNotFoundError,ValueError,KeyError) as e:
  print('FAIL:',str(e),file=sys.stderr);sys.exit(1)
