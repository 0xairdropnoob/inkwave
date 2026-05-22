"""
InkWave Pipeline — Orchestrate multiple AI agents to generate content.
Usage: python src/pipeline.py --prompt "your topic" --format blog
"""

import argparse, time, json
from datetime import datetime
from pathlib import Path
from agents import AgentOrchestrator
from models import ModelRouter
from publishers import BlogPublisher, ThreadPublisher, NewsletterPublisher

PUBLISHERS = {"blog": BlogPublisher, "thread": ThreadPublisher, "newsletter": NewsletterPublisher}

def run_pipeline(prompt: str, fmt: str = "blog", language: str = "en"):
    start = time.time()
    router = ModelRouter()
    orchestrator = AgentOrchestrator(router)

    print(f"📡 Research Agent ({router.get_model('research')}) ..........", end=" ", flush=True)
    research = orchestrator.research(prompt, language=language)
    print(f"DONE [{len(research['sources'])} sources, {research['word_count']} words]")

    print(f"📝 Draft Agent ({router.get_model('draft')}) ...............", end=" ", flush=True)
    draft = orchestrator.draft(prompt, research, language=language)
    print(f"DONE [{draft['word_count']} words]")

    print(f"🔍 Editor Agent ({router.get_model('editor')}) .............", end=" ", flush=True)
    edited = orchestrator.edit(draft, language=language)
    print(f"DONE [readability: {edited['scores']['readability']}/100]")

    publisher = PUBLISHERS.get(fmt, BlogPublisher)()
    output_path = publisher.write(edited, prompt)

    elapsed = time.time() - start
    cost = orchestrator.total_cost()
    print(f"✅ Final output saved: {output_path}")
    print(f"⏱  Total time: {elapsed:.1f}s | Total cost: ${cost:.4f}")

    Path("output") / f"run-{datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
    return output_path

def main():
    p = argparse.ArgumentParser(description="InkWave Content Pipeline")
    p.add_argument("--prompt", "-p", required=True)
    p.add_argument("--format", "-f", default="blog", choices=["blog","thread","newsletter"])
    p.add_argument("--language", "-l", default="en")
    args = p.parse_args()
    run_pipeline(args.prompt, args.format, args.language)

if __name__ == "__main__":
    main()
