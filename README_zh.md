# 知识管理器

基于 ChromaDB 和 sentence-transformers 的语义知识库，支持文章的存储、索引和 AI 驱动的相似性检索。

## 功能特性

- **语义搜索**: 使用 `all-MiniLM-L6-v2` 词向量模型，按语义而非关键词匹配文章
- **文章存储**: 将原始内容保存为 Markdown 文件
- **评论系统**: 可为任意文章添加笔记和批注
- **持久化向量数据库**: ChromaDB 本地存储向量数据
- **URL 抓取**: 自动从 URL 提取并保存文章内容

## 安装

```bash
pip install -r requirements.txt
```

## 配置

在 `~/.claude/knowledge/.env` 文件中设置 OpenAI API Key：

```
OPENAI_API_KEY=sk-xxx
```

## 使用方法

### 添加知识

```bash
# 从 URL 添加
python add_article.py https://example.com/article

# 从文件添加
python add_article.py /path/to/article.md

# 直接输入内容
python add_article.py "这里是文章内容..."
```

### 搜索知识

```bash
# 语义搜索
python recall.py "我要找什么？"

# 列出所有文章
python recall.py --list
```

### 添加评论

直接在 `comments/<article_id>.md` 文件中编辑评论内容。

## 项目结构

```
knowledge/
├── articles/          # 原始文章内容（Markdown 格式）
├── comments/           # 文章评论和批注
├── chroma_db/          # ChromaDB 向量数据库
├── add_article.py      # 添加文章到知识库
├── recall.py           # 语义搜索和召回
└── requirements.txt    # Python 依赖
```

## 依赖

- `chromadb` - 向量数据库
- `openai` - OpenAI API 客户端
- `python-dotenv` - 环境变量管理
- `sentence-transformers` - 本地词向量模型

## 许可证

MIT
