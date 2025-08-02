import unittest
from chunking import Chunker

class TestChunker(unittest.TestCase):
    def setUp(self):
        self.chunker = Chunker()

    def test_categorical_chunking(self):
        items = [
            {'name': 'apple', 'type': 'fruit'},
            {'name': 'banana', 'type': 'fruit'},
            {'name': 'milk', 'type': 'dairy'},
            {'name': 'cheese', 'type': 'dairy'}
        ]
        result = self.chunker.categorical_chunking(items, lambda x: x['type'])
        expected = {
            'fruit': [{'name': 'apple', 'type': 'fruit'}, {'name': 'banana', 'type': 'fruit'}],
            'dairy': [{'name': 'milk', 'type': 'dairy'}, {'name': 'cheese', 'type': 'dairy'}]
        }
        self.assertEqual(result, expected)
        self.assertEqual(self.chunker.categorical_chunking([], lambda x: x['type']), {})
        self.assertEqual(self.chunker.categorical_chunking(items, None), {})

    def test_pattern_based_chunking(self):
        phone = "123-456-7890 987-654-3210"
        result = self.chunker.pattern_based_chunking(phone, r'\d{3}-\d{3}-\d{4}')
        expected = ['123-456-7890', '987-654-3210']
        self.assertEqual(result, expected)
        self.assertEqual(self.chunker.pattern_based_chunking("", r'\d+'), [])
        self.assertEqual(self.chunker.pattern_based_chunking("abc", None), [])

    def test_hierarchical_chunking(self):
        books = [
            {'title': 'Book A', 'genre': 'Fiction', 'author': 'Author X'},
            {'title': 'Book B', 'genre': 'Fiction', 'author': 'Author Y'},
            {'title': 'Book C', 'genre': 'Nonfiction', 'author': 'Author X'}
        ]
        result = self.chunker.hierarchical_chunking(books, [lambda x: x['genre'], lambda x: x['author']])
        expected = {
            'Fiction': {
                'Author X': {'items': [{'title': 'Book A', 'genre': 'Fiction', 'author': 'Author X'}]},
                'Author Y': {'items': [{'title': 'Book B', 'genre': 'Fiction', 'author': 'Author Y'}]}
            },
            'Nonfiction': {
                'Author X': {'items': [{'title': 'Book C', 'genre': 'Nonfiction', 'author': 'Author X'}]}
            }
        }
        self.assertEqual(result, expected)
        self.assertEqual(self.chunker.hierarchical_chunking([], [lambda x: x['genre']]), {})
        self.assertEqual(self.chunker.hierarchical_chunking(books, []), {})

    def test_semantic_chunking(self):
        tagged_tokens = [('The', 'DT'), ('quick', 'JJ'), ('fox', 'NN'), ('jumps', 'VB'), ('Big', 'JJ'), ('dog', 'NN')]
        result = self.chunker.semantic_chunking(tagged_tokens)
        expected = [
            ('The fox', [('The', 'DT'), ('fox', 'NN')]),
            ('Big dog', [('Big', 'JJ'), ('dog', 'NN')])
        ]
        self.assertEqual(result, expected)
        self.assertEqual(self.chunker.semantic_chunking([]), [])
        self.assertEqual(self.chunker.semantic_chunking([('jumps', 'VB')]), [])
        self.assertEqual(self.chunker.semantic_chunking("invalid"), [])

    def test_data_chunking(self):
        numbers = list(range(10))
        result = self.chunker.data_chunking(numbers, 3)
        expected = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9]]
        self.assertEqual(result, expected)
        self.assertEqual(self.chunker.data_chunking([], 3), [])
        self.assertEqual(self.chunker.data_chunking(numbers, 0), [])
        self.assertEqual(self.chunker.data_chunking("invalid", 3), [])

if __name__ == '__main__':
    unittest.main()