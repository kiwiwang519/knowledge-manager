#!/usr/bin/env python3
"""添加文章到知识库，同时存储原始内容和embedding"""

import sys
import hashlib
import re
from datetime import datetime
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

# 路径配置
KNOWLEDGE_DIR = Path.home() / ".claude" / "knowledge"
ARTICLES_DIR = KNOWLEDGE_DIR / "articles"
COMMENTS_DIR = KNOWLEDGE_DIR / "comments"
CHROMA_DIR = KNOWLEDGE_DIR / "chroma_db"

# 加载本地模型
MODEL = SentenceTransformer('all-MiniLM-L6-v2')

def get_embedding(text):
    """调用本地模型获取 embedding"""
    return MODEL.encode(text).tolist()

def fetch_url_content(url):
    """从URL抓取文章内容"""
    import urllib.request
    from urllib.error import URLError

    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
    }

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as response:
        html = response.read().decode('utf-8')

    # 简单提取正文（去掉HTML标签）
    # 移除script和style标签
    html = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.DOTALL)
    html = re.sub(r'<style[^>]*>.*?</style>', '', html, flags=re.DOTALL)

    # 提取title
    title_match = re.search(r'<title[^>]*>([^<]+)</title>', html)
    title = title_match.group(1).strip() if title_match else url

    # 移除HTML标签，保留文本
    text = re.sub(r'<[^>]+>', ' ', html)
    # 合并多余空格
    text = re.sub(r'\s+', ' ', text).strip()

    return title, text

def main():
    if len(sys.argv) < 2:
        print("用法: add_article.py <文件路径|URL|文章内容>")
        sys.exit(1)

    input_content = sys.argv[1]

    # 判断是URL、文件还是直接内容
    if input_content.startswith('http://') or input_content.startswith('https://'):
        # URL
        url = input_content
        try:
            title, content = fetch_url_content(url)
            source = url
        except Exception as e:
            print(f"✗ 抓取失败: {e}")
            sys.exit(1)
    else:
        input_path = Path(input_content)
        if input_path.exists() and input_path.is_file():
            with open(input_path, 'r', encoding='utf-8') as f:
                content = f.read()
            title = input_path.stem
            source = str(input_path.resolve())
        else:
            content = input_content
            title = content[:50].replace('\n', ' ') + '...'
            source = "direct_input"

    # 生成唯一ID
    article_id = hashlib.md5(content.encode()).hexdigest()[:12]

    # 保存原始文章
    article_file = ARTICLES_DIR / f"{article_id}.md"
    with open(article_file, 'w', encoding='utf-8') as f:
        f.write(f"# {title}\n\n")
        f.write(f"Source: {source}\n")
        f.write(f"Added: {datetime.now().isoformat()}\n")
        f.write(f"Article ID: {article_id}\n")
        f.write("---\n\n")
        f.write(content)

    # 保存评论文件
    comment_file = COMMENTS_DIR / f"{article_id}.md"
    if not comment_file.exists():
        with open(comment_file, 'w', encoding='utf-8') as f:
            f.write(f"# Comments for: {title}\n\n")
            f.write(f"Article ID: {article_id}\n")
            f.write("---\n\n")

    # 初始化 ChromaDB
    chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = chroma_client.get_or_create_collection(name="articles")

    # 获取 embedding 并存储
    try:
        embedding = get_embedding(content)
        collection.add(
            ids=[article_id],
            embeddings=[embedding],
            documents=[content],
            metadatas=[{
                "title": title,
                "source": source,
                "article_file": str(article_file),
                "comment_file": str(comment_file)
            }]
        )
        print(f"✓ 文章已添加并索引")
        print(f"  ID: {article_id}")
        print(f"  标题: {title}")
        print(f"  来源: {source}")
        print(f"  文章文件: {article_file}")
        print(f"  评论文件: {comment_file}")
    except Exception as e:
        print(f"✗ 添加失败: {e}")
        print(f"  文章已保存到: {article_file}")
        sys.exit(1)

if __name__ == "__main__":
    main()
