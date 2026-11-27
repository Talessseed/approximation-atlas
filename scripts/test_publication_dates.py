"""Publication dates preserve evidence, chronology and incomplete precision."""
import unittest

from build import compile_publication_dates


class PublicationDateTests(unittest.TestCase):
    def paper(self, **changes):
        return {'id':'paper', 'year':2026, 'title':'Unchanged citation title',
                'url':'https://example.org/paper', **changes}

    def event(self, value, precision='day', kind='publication'):
        return {'date':value, 'precision':precision, 'kind':kind,
                'url':'https://example.org/date', 'evidence':'Primary publication metadata.'}

    def compile(self, events, **changes):
        paper = self.paper(**changes)
        registry = {'version':1, 'checked':'2026-11-27',
                    'entries':[{'paperId':paper['id'], 'events':events}]}
        compile_publication_dates([paper], registry)
        return paper

    def test_first_submission_precedes_a_later_journal_year_without_rewriting_the_citation(self):
        paper = self.compile([self.event('2026-04-11'), self.event('2024-11-28', kind='arxiv')])
        self.assertEqual(paper['firstPublished']['date'], '2024-11-28')
        self.assertEqual(paper['firstPublished']['kind'], 'arxiv')
        self.assertEqual(paper['year'], 2026)
        self.assertEqual(paper['title'], 'Unchanged citation title')

    def test_an_earlier_publication_precedes_a_later_arxiv_upload(self):
        paper = self.compile([self.event('2025-01-03', kind='arxiv'), self.event('2024-12-09')])
        self.assertEqual(paper['firstPublished']['date'], '2024-12-09')

    def test_partial_dates_keep_their_actual_precision(self):
        for value, precision in [('2020','year'), ('2020-08','month')]:
            with self.subTest(precision=precision):
                record = self.compile([self.event(value, precision)])['firstPublished']
                self.assertEqual(record['date'], value)
                self.assertEqual(record['precision'], precision)

    def test_a_new_paper_without_date_evidence_falls_back_to_its_year(self):
        paper = self.paper()
        compile_publication_dates([paper], {'version':1, 'checked':'2026-11-27', 'entries':[]})
        self.assertEqual(paper['firstPublished']['date'], '2026')
        self.assertEqual(paper['firstPublished']['kind'], 'citation-year')

    def test_invalid_calendar_dates_and_falsely_precise_dates_are_rejected(self):
        for event in [self.event('2025-02-29'), self.event('2026-13', 'month'), self.event('2026-01-01','year')]:
            with self.subTest(event=event), self.assertRaisesRegex(AssertionError, 'Invalid publication'):
                self.compile([event])

    def test_duplicate_and_unknown_paper_ids_are_rejected(self):
        registry = {'version':1, 'checked':'2026-11-27',
                    'entries':[{'paperId':'missing', 'events':[self.event('2026-01-01')]}]}
        with self.assertRaisesRegex(AssertionError, 'Unknown publication-date'):
            compile_publication_dates([self.paper()], registry)
        registry['entries'] = [{'paperId':'paper', 'events':[self.event('2026-01-01')]}]*2
        with self.assertRaisesRegex(AssertionError, 'Duplicate publication-date'):
            compile_publication_dates([self.paper()], registry)


if __name__ == '__main__':
    unittest.main(verbosity=2)
