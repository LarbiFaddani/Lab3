import csv
import tempfile
import unittest
from pathlib import Path
from lab3.strategy import (
    ROOT,load_definitions,group,query,balanced_boolean,export_queries,
    audit_journal,REQUIRED_JOURNAL_COLUMNS
)

class TestStrategy(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.data=load_definitions()

    def test_two_topics(self):
        self.assertEqual(set(self.data),{'blockchain_fl','android_example'})

    def test_three_concepts_per_topic(self):
        for topic in self.data.values():self.assertEqual(len(topic['concepts']),3)

    def test_orig_q0_exact_terms(self):
        q=query('blockchain_fl','Q0')
        for term in ['"distributed ledger"','"federated learning"','"poisoning attack"']:
            self.assertIn(term,q)

    def test_query_versions_are_distinct(self):
        self.assertEqual(len({query('blockchain_fl',v) for v in ['Q1','Q2','Q3']}),3)

    def test_each_regular_query_has_three_groups(self):
        for topic in self.data:
            for v in ['Q1','Q2','Q3']:
                self.assertTrue(balanced_boolean(query(topic,v)))

    def test_sensitivity_has_two_groups(self):
        q=query('blockchain_fl','QS')
        self.assertTrue(balanced_boolean(q,expected_groups=2))
        self.assertNotIn('"secure aggregation"',q)

    def test_scopus_field(self):
        q=query('blockchain_fl','Q3','scopus')
        self.assertTrue(q.startswith('TITLE-ABS-KEY('))
        self.assertTrue(balanced_boolean(q))

    def test_wos_topic_field(self):
        q=query('blockchain_fl','Q2','wos')
        self.assertTrue(q.startswith('TS=('))
        self.assertTrue(balanced_boolean(q))

    def test_no_not_in_queries(self):
        for topic in self.data:
            for v in ['Q1','Q2','Q3']:
                self.assertNotIn(' NOT ',query(topic,v))

    def test_bad_duplicate_synonyms(self):
        with self.assertRaises(ValueError):group(['security','SECURITY'])

    def test_quote_multiword_term(self):
        self.assertEqual(group(['blockchain','distributed ledger']),'(blockchain OR "distributed ledger")')

    def test_export_matches_generator(self):
        with tempfile.TemporaryDirectory() as td:
            paths=export_queries(Path(td))
            self.assertEqual(len(paths),21)  # 5*3 + 3*2
            generated=Path(td)/'blockchain_fl'/'Q2_scopus.txt'
            self.assertEqual(generated.read_text(encoding='utf8').strip(),query('blockchain_fl','Q2','scopus'))

    def test_journal_stub_coherent(self):
        self.assertEqual(audit_journal(ROOT/'data/journal_recherches.csv'),[])

    def test_audit_rejects_fake_counts_for_unexecuted(self):
        with tempfile.TemporaryDirectory() as td:
            dst=Path(td)/'audit.csv'
            with dst.open('w',encoding='utf8',newline='') as f:
                w=csv.DictWriter(f,fieldnames=REQUIRED_JOURNAL_COLUMNS);w.writeheader()
                row={c:'' for c in REQUIRED_JOURNAL_COLUMNS}
                row.update(execution_id='BAD-001',status='NON_EXECUTEE',nombre_resultats='450')
                w.writerow(row)
            self.assertTrue(audit_journal(dst))

    def test_demo_precision_70_percent(self):
        with (ROOT/'data/scenario_simule.csv').open(encoding='utf8',newline='') as f:
            values=list(csv.DictReader(f))
        self.assertEqual(len(values),1)
        r=values[0]
        self.assertEqual(int(r['resultats_hypothetiques']),450)
        self.assertEqual(100*int(r['pertinents_hypothetiques'])/int(r['echantillon_hypothetique']),70)


    def _audit_rows(self, rows):
        with tempfile.TemporaryDirectory() as td:
            dst=Path(td)/'a.csv'
            with dst.open('w',encoding='utf8',newline='') as f:
                w=csv.DictWriter(f,fieldnames=REQUIRED_JOURNAL_COLUMNS);w.writeheader()
                for r in rows:
                    row={c:'' for c in REQUIRED_JOURNAL_COLUMNS}; row.update(r); w.writerow(row)
            return audit_journal(dst)

    def test_executed_search_without_precision_is_accepted(self):
        ok=dict(execution_id='X1',status='EXECUTEE',date_heure_iso='2026-11-22',champs='TS',filtres='2020-2026',nombre_resultats='100')
        self.assertEqual(self._audit_rows([ok]),[])

    def test_executed_search_needs_context_and_count(self):
        self.assertTrue(self._audit_rows([dict(execution_id='X2',status='EXECUTEE',nombre_resultats='10')]))
        self.assertTrue(self._audit_rows([dict(execution_id='X3',status='EXECUTEE',date_heure_iso='2026-11-22',champs='TS',filtres='f')]))

    def test_partial_precision_is_rejected(self):
        bad=dict(execution_id='X4',status='EXECUTEE',date_heure_iso='2026-11-22',champs='TS',filtres='f',nombre_resultats='100',n_evalues='10',n_pertinents='7')
        self.assertTrue(self._audit_rows([bad]))
        good=dict(bad,precision_at_n='70')
        self.assertEqual(self._audit_rows([good]),[])

    def test_real_q0_executions_recorded_from_lab4(self):
        with (ROOT/'data/journal_recherches.csv').open(encoding='utf-8-sig',newline='') as f:
            rows=[r for r in csv.DictReader(f) if r['status']=='EXECUTEE']
        counts={r['database']:int(r['nombre_resultats']) for r in rows}
        self.assertEqual(counts,{'Scopus':3751,'Web of Science':2416,'IEEE Xplore':3574,'ACM DL':1559,'OpenAlex':4570})
        self.assertTrue(all(r['topic']=='blockchain_fl' and r['query_version'].startswith('Q0') for r in rows))
        self.assertEqual(sum(v for k,v in counts.items() if k!='ACM DL'),14311)

if __name__=='__main__':unittest.main()
