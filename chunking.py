class Chunker:
    def __init__(self):
        pass

    def categorical_chunking(self, items, category_key):
        """Group items by a specified category key (e.g., type or attribute)."""
        if not items or not callable(category_key):
            return {}
        chunks = {}
        for item in items:
            category = category_key(item)
            if category not in chunks:
                chunks[category] = []
            chunks[category].append(item)
        return chunks

    def pattern_based_chunking(self, sequence, pattern):
        """Chunk a sequence (e.g., string) based on a regex pattern."""
        if not isinstance(sequence, str) or not pattern:
            return []
        import re
        matches = re.findall(pattern, sequence)
        return matches

    def hierarchical_chunking(self, items, hierarchy_levels):
        """Organize items into a nested dictionary based on multiple levels of keys."""
        if not items or not hierarchy_levels:
            return {}
        from collections import defaultdict
        import json
        def nested_defaultdict():
            return defaultdict(nested_defaultdict)
        hierarchy = nested_defaultdict()
        for item in items:
            current = hierarchy
            for level_key in hierarchy_levels:
                key = level_key(item)
                if isinstance(current, defaultdict) and key is not None:
                    current = current[key]
                else:
                    break
            current['items'] = current.get('items', []) + [item]
        return json.loads(json.dumps(hierarchy))  # Convert defaultdict to dict

    def semantic_chunking(self, tagged_tokens):
        """Chunk POS-tagged tokens into noun phrases (e.g., DT? NN|NNP, JJ NN|NNP if no DT)."""
        if not isinstance(tagged_tokens, list):
            return []
        chunks = []
        i = 0
        while i < len(tagged_tokens):
            token, tag = tagged_tokens[i]
            if tag in ['NN', 'NNP']:
                chunk = []
                # Check for DT up to two tokens back, include it if present
                if i > 0 and tagged_tokens[i-1][1] == 'DT':
                    chunk.append(tagged_tokens[i-1])
                elif i > 1 and tagged_tokens[i-2][1] == 'DT':
                    chunk.append(tagged_tokens[i-2])
                # Include JJ only if no DT was included and JJ directly precedes NN/NNP
                elif i > 0 and tagged_tokens[i-1][1] == 'JJ':
                    chunk.append(tagged_tokens[i-1])
                chunk.append(tagged_tokens[i])
                chunk_text = ' '.join(t for t, _ in chunk)
                chunks.append((chunk_text, chunk))
                i += 1
            else:
                i += 1
        return chunks

    def data_chunking(self, data, chunk_size):
        """Split a large dataset (e.g., list) into fixed-size chunks."""
        if not isinstance(data, list) or chunk_size <= 0:
            return []
        return [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)]

if __name__ == "__main__":
    chunker = Chunker()

    # Example: Categorical Chunking (group groceries by type)
    groceries = [
        {'name': 'apple', 'type': 'fruit'},
        {'name': 'banana', 'type': 'fruit'},
        {'name': 'milk', 'type': 'dairy'},
        {'name': 'cheese', 'type': 'dairy'}
    ]
    categorical_chunks = chunker.categorical_chunking(groceries, lambda x: x['type'])
    print("Categorical Chunks:", categorical_chunks)

    # Example: Pattern-Based Chunking (split phone number)
    phone = "123-456-7890"
    pattern_chunks = chunker.pattern_based_chunking(phone, r'\d{3}-\d{3}-\d{4}|\d{3}')
    print("Pattern-Based Chunks:", pattern_chunks)

    # Example: Hierarchical Chunking (organize books by genre and author)
    books = [
        {'title': 'Book A', 'genre': 'Fiction', 'author': 'Author X'},
        {'title': 'Book B', 'genre': 'Fiction', 'author': 'Author Y'},
        {'title': 'Book C', 'genre': 'Nonfiction', 'author': 'Author X'}
    ]
    hierarchical_chunks = chunker.hierarchical_chunking(books, [lambda x: x['genre'], lambda x: x['author']])
    print("Hierarchical Chunks:", hierarchical_chunks)

    # Example: Semantic Chunking (noun phrases from POS-tagged tokens)
    tagged_tokens = [('The', 'DT'), ('quick', 'JJ'), ('fox', 'NN'), ('jumps', 'VB'), ('Big', 'JJ'), ('dog', 'NN')]
    semantic_chunks = chunker.semantic_chunking(tagged_tokens)
    print("Semantic Chunks:", semantic_chunks)

    # Example: Data Chunking (split large list into smaller chunks)
    numbers = list(range(10))
    data_chunks = chunker.data_chunking(numbers, 3)
    print("Data Chunks:", data_chunks)