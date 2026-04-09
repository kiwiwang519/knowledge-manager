# Knowledge Manager

A semantic knowledge base powered by ChromaDB and sentence-transformers, designed to store, index, and retrieve articles with AI-driven similarity search.

## Features

- **Semantic Search**: Uses `all-MiniLM-L6-v2` embeddings to find articles by meaning, not just keywords
- **Article Storage**: Saves original content as Markdown files
- **Comments System**: Add notes and annotations to any article
- **Persistent Vector Database**: ChromaDB stores embeddings locally
- **URL Fetching**: Automatically extract and save article content from URLs

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Set your OpenAI API key in `~/.claude/knowledge/.env`:

```
OPENAI_API_KEY=sk-xxx
```

## Usage

### Add an Article

```bash
# From a URL
python add_article.py https://example.com/article

# From a file
python add_article.py /path/to/article.md

# From direct text
python add_article.py "Article content here..."
```

### Search Articles

```bash
# Semantic search
python recall.py "what am I looking for?"

# List all articles
python recall.py --list
```

### Add Comments

Edit the comment file directly at `comments/<article_id>.md`.

## Project Structure

```
knowledge/
├── articles/          # Original article content (Markdown)
├── comments/          # Article comments and annotations
├── chroma_db/         # ChromaDB vector database
├── add_article.py     # Add articles to the knowledge base
├── recall.py          # Semantic search and retrieval
└── requirements.txt   # Python dependencies
```

## Dependencies

- `chromadb` - Vector database
- `openai` - OpenAI API client
- `python-dotenv` - Environment variable management
- `sentence-transformers` - Local embedding model

## License

MIT
