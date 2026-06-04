from __future__ import annotations

import json
import os
from typing import Any

from openai import APIConnectionError, APIStatusError, OpenAI

from toutiao_search_crawler import ArticleData

MINIMAX_BASE_URL = "https://api.minimaxi.com/v1"
DEFAULT_MINIMAX_MODEL = "MiniMax-M2.7"


def summarize_articles(articles: list[ArticleData]) -> str:
    api_key = os.getenv("MINIMAX_API_KEY")
    if not api_key:
        raise RuntimeError("请先设置 MINIMAX_API_KEY 环境变量，或在 .env 文件中填写该值。")

    client = OpenAI(
        api_key=api_key,
        base_url=MINIMAX_BASE_URL,
        timeout=60.0,
        max_retries=1,
    )

    payload = [_compact_article(article) for article in articles]
    try:
        response = client.chat.completions.create(
            model=os.getenv("MINIMAX_MODEL", DEFAULT_MINIMAX_MODEL),
            messages=[
                {
                    "role": "system",
                    "content": (
                        "你是一个中文资讯分析助手。请基于用户提供的今日头条文章数据，"
                        "总结核心信息、共同趋势、重要事实和潜在风险。不要编造未提供的信息。"
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        "请总结下面的爬取结果，输出中文。建议包含：1. 总览；"
                        "2. 要点列表；3. 值得继续关注的问题。\n\n"
                        f"{json.dumps(payload, ensure_ascii=False, indent=2)}"
                    ),
                },
            ],
            temperature=0.3,
        )
    except APIConnectionError as exc:
        raise RuntimeError(
            "连接 MiniMax OpenAI 兼容接口失败。当前固定接口地址为 "
            f"{MINIMAX_BASE_URL}。请检查当前网络是否需要代理，"
            "或是否阻断了该域名。"
        ) from exc
    except APIStatusError as exc:
        raise RuntimeError(
            f"MiniMax 接口返回错误：HTTP {exc.status_code}，{exc.response.text}"
        ) from exc
    return response.choices[0].message.content or ""

def _compact_article(article: ArticleData) -> dict[str, Any]:
    data = article.to_dict()
    content = data.get("content")
    if isinstance(content, str) and len(content) > 4000:
        data["content"] = content[:4000] + "...[已截断]"
    return data
