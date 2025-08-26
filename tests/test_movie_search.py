import unittest
import pandas as pd
from movie_search import search_movies

class TestMovieSearch(unittest.TestCase):
    def test_search_movies_output_format(self):
        results = search_movies("spy thriller", top_n=2)
        self.assertIsInstance(results, pd.DataFrame)
        self.assertIn('title', results.columns)
        self.assertIn('plot', results.columns)
        self.assertIn('similarity', results.columns)

    def test_search_movies_top_n(self):
        n = 3
        results = search_movies("romantic", top_n=n)
        self.assertEqual(len(results), n)

    def test_search_movies_similarity_range(self):
        results = search_movies("action", top_n=2)
        self.assertTrue(((results['similarity'] >= 0) & (results['similarity'] <= 1)).all())

    def test_search_movies_relevance(self):
        query = "Paris"
        results = search_movies(query, top_n=1)
        # The most similar movie should have a non-zero similarity
        self.assertGreater(results.iloc[0]['similarity'], 0)
