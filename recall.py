#!/usr/bin/env python3
"""根据语义相似度召回相关文章"""

import sys
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

# 路径配置
KNOWLEDGE_DIR = Path.home() / ".claude" / "knowledge"
CHROMA_DIR = KNOWLEDGE_DIR / "chroma_db"

# 加载本地模型
MODEL = SentenceTransformer('all-MiniLM-L6-v2')

def get_embedding(text):
    """调用本地模型获取 embedding"""
    return MODEL.encode(text).tolist()

def main():
    if len(sys.argv) < 2:
        print("用法: recall.py <查询内容>")
        print("  或: recall.py --list  查看所有已索引文章")
        sys.exit(1)

    query = sys.argv[1]

    # 初始化 ChromaDB
    chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = chroma_client.get_or_create_collection(name="articles")

    if query == "--list":
        result = collection.get(include=["metadatas"])
        if not result["ids"]:
            print("知识库为空，还没有添加任何文章。")
            return

        print(f"共 {len(result['ids'])} 篇文章：\n")
        for i, (id_, meta) in enumerate(zip(result["ids"], result["metadatas"])):
            print(f"{i+1}. {meta.get('title', '无标题')}")
            print(f"   ID: {id_}")
            print(f"   来源: {meta.get('source', '未知')}")
            print()
        return

    # 语义检索
    try:
        query_embedding = get_embedding(query)
    except Exception as e:
        print(f"✗ 获取embedding失败: {e}")
        sys.exit(1)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(5, collection.count()),
        include=["documents", "metadatas"]
    )

    if not results["ids"] or len(results["ids"][0]) == 0:
        print("没有找到相关文章。")
        return

    print(f"找到 {len(results['ids'][0])} 篇相关文章：\n")

    for i, (id_, doc, meta) in enumerate(zip(
        results["ids"][0],
        results["documents"][0],
        results["metadatas"][0]
    )):
        print(f"--- 结果 {i+1} ---")
        print(f"标题: {meta.get('title', '无标题')}")
        print(f"ID: {id_}")
        print(f"文章文件: {meta.get('article_file', 'N/A')}")
        print(f"评论文件: {meta.get('comment_file', 'N/A')}")
        print(f"\n内容预览:\n{doc[:500]}...")
        print()

if __name__ == "__main__":
    main()
