from __future__ import annotations

import argparse
import asyncio
import logging
import os

from dotenv import load_dotenv

from summarizer import summarize_articles
from toutiao_search_crawler.crawler import DEFAULT_KEYWORD, ToutiaoCrawler


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Crawl Toutiao search results and summarize them with an OpenAI-compatible LLM.")
    parser.add_argument(
        "--keyword",
        default=os.getenv("TOUTIAO_SEARCH_KEYWORD", DEFAULT_KEYWORD),
        help="今日头条搜索关键词。",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=int(os.getenv("TOUTIAO_LIMIT", "5")),
        help="最多抓取的文章数量。",
    )
    parser.add_argument(
        "--concurrency",
        type=int,
        default=int(os.getenv("TOUTIAO_CONCURRENCY", "4")),
        help="文章详情页并发抓取数量。",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=float(os.getenv("TOUTIAO_DELAY_SECONDS", "0.8")),
        help="单个文章详情页抓取后的等待秒数。",
    )
    parser.add_argument("--headed", action="store_true", help="显示浏览器窗口，便于调试。")
    return parser


async def async_main() -> None:
    load_dotenv()
    args = build_parser().parse_args()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s - %(message)s",
    )

    crawler = ToutiaoCrawler(
        headless=not args.headed,
        delay_seconds=args.delay,
        concurrency=args.concurrency,
    )

    articles = await crawler.crawl(keyword=args.keyword, limit=args.limit)
    if not articles:
        print("没有抓取到可总结的数据。")
        return

    summary = summarize_articles(articles)
    print("\n===== 大模型总结结果 =====\n")
    print(summary)


def main() -> None:
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
