"""InkWave Agents — Multi-agent orchestration layer."""
import os
from typing import Any
from models import ModelRouter

class AgentOrchestrator:
    def __init__(self, router: ModelRouter):
        self.router = router
        self._costs: list[float] = []

    def research(self, prompt: str, language: str = "en") -> dict[str, Any]:
        model = self.router.get_model("research")
        result = self._call_agent("research", {"prompt": prompt, "model": model, "language": language})
        self._costs.append(result.get("cost", 0.01))
        return result

    def draft(self, prompt: str, research: dict, language: str = "en") -> dict[str, Any]:
        model = self.router.get_model("draft")
        result = self._call_agent("draft", {"prompt": prompt, "research": research, "model": model, "language": language})
        self._costs.append(result.get("cost", 0.02))
        return result

    def edit(self, draft: dict, language: str = "en") -> dict[str, Any]:
        model = self.router.get_model("editor")
        result = self._call_agent("edit", {"draft": draft, "model": model, "language": language})
        self._costs.append(result.get("cost", 0.01))
        return result

    def total_cost(self) -> float:
        return sum(self._costs)

    def _call_agent(self, agent_type: str, params: dict) -> dict[str, Any]:
        return self._mock_agent_response(agent_type, params)

    def _mock_agent_response(self, agent_type: str, params: dict) -> dict[str, Any]:
        prompt = params.get("prompt", "")

wc = {"research": 2300, "draft": 1800, "edit": 1800}.get(agent_type, 1000)
        return {
            "research": {"sources": [{"title": f"Source {i}", "url": f"https://example.com/{i}"} for i in range(1,5)], "word_count": wc, "key_facts": [f"Key insight about {prompt[:40]}..."], "cost": 0.015},
            "draft": {"title": prompt[:80], "content": f"# {prompt}\n\n## Introduction\n\n...", "word_count": wc, "cost": 0.03},
            "edit": {"content": f"# {prompt}\n\n## Introduction\n\n...", "word_count": wc, "scores": {"readability": 89, "factuality": 94, "seo": 82}, "cost": 0.012},
        }.get(agent_type, {"title": prompt[:80], "content": f"# {prompt}", "word_count": wc, "cost": 0.02})
