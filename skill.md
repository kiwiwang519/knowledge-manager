# Knowledge Manager Skill

A semantic knowledge base skill for Claude Code, powered by ChromaDB and sentence-transformers.

## Triggers

When the user inputs one of the following patterns, this skill is invoked:

### 1. Add Knowledge
```
添加知识: <article content>
添加知识 @<file path>
```

Stores an article in the knowledge base and automatically generates embeddings.

### 2. Search Knowledge
```
搜索知识: <query content>
搜知识: <query content>
```

Retrieves articles based on semantic similarity.

### 3. List Knowledge
```
列出知识
```

View all saved articles.

### 4. Add Comment
```
评论 <article_id>: <comment content>
```

Add a comment to a specific article.

## Directory Structure
```
~/.claude/knowledge/
├── articles/           # Original articles
├── comments/           # Comment files
├── chroma_db/          # Vector database
├── add_article.py      # Add article script
├── recall.py          # Retrieval script
└── requirements.txt   # Dependencies
```

## Dependencies
- chromadb
- openai
- python-dotenv
- sentence-transformers

## Configuration
Set the environment variable `OPENAI_API_KEY`, or create a `~/.claude/knowledge/.env` file:
```
OPENAI_API_KEY=sk-xxx
```

## Usage Examples

```bash
# Add from URL
python add_article.py https://example.com/article

# Add from file
python add_article.py /path/to/file.md

# Search
python recall.py "machine learning concepts"

# List all
python recall.py --list
```
