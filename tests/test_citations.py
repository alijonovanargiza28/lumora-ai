from app.citations import normalize_citations

def test_citation_numbers_and_ranges_are_validated():
 assert normalize_citations('A [1, 2] B [2-4]',4)=='A [1] [2] B [2] [3] [4]'
 assert normalize_citations('A [1, 9] B [2-5]',4)=='A [unverified reference removed] B [unverified reference removed]'
 assert normalize_citations('A [0] B [5-2]',4)=='A [unverified reference removed] B [unverified reference removed]'
