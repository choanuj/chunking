# Chunking Library

## What is Chunking?

Chunking is the process of breaking down large or complex information into smaller, manageable units or "chunks" to enhance processing, understanding, and memory retention. It leverages the brain's ability to group related items, reducing cognitive load and improving efficiency. In computing, chunking is used to process large datasets, analyze text, or organize data logically.

## Why is Chunking Used?

Chunking is used to:
- **Improve Memory**: By grouping information (e.g., phone numbers as 123-456-7890), it aligns with human working memory limits (5–9 items, per Miller’s Law).
- **Enhance Comprehension**: Organizing data into meaningful units (e.g., noun phrases in text) aids understanding.
- **Optimize Processing**: Splitting large datasets into smaller chunks improves computational efficiency in tasks like data analysis or machine learning.
- **Facilitate Learning**: Structured chunks make studying or memorizing easier (e.g., grouping vocabulary by category).
- **Support NLP**: In natural language processing, chunking extracts meaningful phrases (e.g., noun phrases) for tasks like text analysis or information extraction.

## How is Chunking Done?

Chunking can be implemented in various ways, depending on the context:
1. **Categorical Chunking**: Grouping items by shared attributes (e.g., groceries by type: fruits, dairy).
2. **Pattern-Based Chunking**: Splitting sequences based on patterns (e.g., splitting a phone number into parts using regex).
3. **Hierarchical Chunking**: Organizing data into nested structures (e.g., books by genre, then author).
4. **Semantic Chunking**: Grouping text into meaningful units based on linguistic structure (e.g., noun phrases like "The fox").
5. **Data Chunking**: Dividing large datasets into fixed-size chunks for processing (e.g., splitting a list into groups of 1000).

## What Does This Code Do?

The `chunking.py` file provides a Python `Chunker` class that implements five types of chunking:
- **Categorical Chunking** (`categorical_chunking`): Groups items by a user-defined category key. Example: Groups groceries into `{'fruit': [...], 'dairy': [...]}`.
- **Pattern-Based Chunking** (`pattern_based_chunking`): Splits strings using regex patterns. Example: Splits "123-456-7890" into `['123-456-7890']`.
- **Hierarchical Chunking** (`hierarchical_chunking`): Organizes items into a nested dictionary based on multiple keys. Example: Groups books by genre, then author.
- **Semantic Chunking** (`semantic_chunking`): Extracts noun phrases from POS-tagged tokens using the grammar `{DT? NN|NNP}` or `{JJ NN|NNP}` when no DT is present. Example: Converts `[('The', 'DT'), ('fox', 'NN')]` to `[('The fox', [('The', 'DT'), ('fox', 'NN')])]`.
- **Data Chunking** (`data_chunking`): Splits lists into fixed-size chunks. Example: Splits `[0, 1, 2, 3, 4]` into `[[0, 1, 2], [3, 4]]` with chunk size 3.

### Features
- **Modular**: Each method is independent and reusable.
- **Lightweight**: Uses only standard Python libraries (`re`, `json`, `collections`).
- **Tested**: Includes a comprehensive test suite (`test_chunking.py`) that verifies all methods, with all tests passing successfully.

### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/chunking.git
   cd chunking
   ```
2. (Optional) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Run the example script:
   ```bash
   python3 chunking.py
   ```
4. Run the test suite:
   ```bash
   python3 -m unittest test_chunking.py -v
   ```

### Usage
Use the `Chunker` class in your Python projects:
```python
from chunking import Chunker
chunker = Chunker()

# Example: Categorical chunking
items = [{'name': 'apple', 'type': 'fruit'}, {'name': 'milk', 'type': 'dairy'}]
chunks = chunker.categorical_chunking(items, lambda x: x['type'])
print(chunks)

# Example: Semantic chunking
tagged_tokens = [('The', 'DT'), ('fox', 'NN')]
chunks = chunker.semantic_chunking(tagged_tokens)
print(chunks)
```

### Installation for Other Projects
1. **Local Copy**:
   - Copy `chunking.py` to your project folder.
   - Import and use:
     ```python
     from chunking import Chunker
     ```
2. **Git Submodule**:
   - Add as a submodule:
     ```bash
     git submodule add https://github.com/<your-username>/chunking.git
     ```
   - Import in your project as above.
3. **Package Installation** (if you publish to PyPI, see below):
   - Install via pip (after publishing):
     ```bash
     pip install chunking
     ```

### Testing
The `test_chunking.py` file includes a comprehensive test suite for all chunking methods, covering valid inputs and edge cases. Run it with:
```bash
python3 -m unittest test_chunking.py -v
```
All tests pass, ensuring reliability.

### Requirements
- Python 3.x
- No external dependencies (uses standard libraries: `re`, `json`, `collections`).

### Example Outputs
```python
# Categorical
{'fruit': [{'name': 'apple', 'type': 'fruit'}, ...], 'dairy': [...]}

# Pattern-Based
['123-456-7890']

# Hierarchical
{'Fiction': {'Author X': {'items': [...]}, ...}, ...}

# Semantic
[('The fox', [('The', 'DT'), ('fox', 'NN')]), ...]

# Data
[[0, 1, 2], [3, 4, 5], ...]
```

### License
This project is licensed under the MIT License. See the `LICENSE` file for details.

This library provides a robust foundation for chunking tasks in data processing, NLP, and organizational applications.