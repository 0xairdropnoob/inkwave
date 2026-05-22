"""InkWave Models — Smart model routing across multiple LLM providers."""
from pathlib import Path
from typing import Optional

class ModelRouter:
    DEFAULT_ROUTES = {"research": "mimo-v2.5", "draft": "claude-sonnet-4", "editor": "gpt-4o", "translate": "gemini-2.5-pro", "summarize": "doubao-pro"}
    MODEL_PROVIDERS = {"mimo-v2.5": "Xiaomi MiMo", "claude-sonnet-4": "Anthropic Claude", "claude-opus-4": "Anthropic Claude", "gpt-4o": "OpenAI GPT", "gpt-4.1": "OpenAI GPT", "deepseek-v3": "DeepSeek", "deepseek-r1": "DeepSeek", "gemini-2.5-pro": "Google Gemini", "doubao-pro": "ByteDance Doubao", "minimax-abab": "MiniMax"}

    def __init__(self, config_path: Optional[str] = None):
        self.routes = dict(self.DEFAULT_ROUTES)
        self._usage: dict[str, int] = {}
        if config_path:
            self._load_config(config_path)
        elif Path("config/models.yaml").exists():
            self._load_config(str(Path("config/models.yaml")))

    def _load_config(self, path: str):
        try:
            import yaml
            with open(path) as f:
                config = yaml.safe_load(f)
            if config and "models" in config:
                for role, info in config["models"].items():
                    self.routes[role] = info.get("primary", self.routes.get(role)) if isinstance(info, dict) else info
        except ImportError:
            pass

    def get_model(self, role: str) -> str:
        model = self.routes.get(role, "gpt-4o")
        self._usage[model] = self._usage.get(model, 0) + 1
        return model

    def usage_report(self) -> dict[str, int]:
        return dict(self._usage)

    def list_providers(self) -> dict[str, str]:
        return dict(self.MODEL_PROVIDERS)
