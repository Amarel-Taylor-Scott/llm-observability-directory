"""LLM Observability Directory — curated registry.

A catalog of tools for observing, tracing, evaluating, and monitoring LLM apps in
development and production: tracing/monitoring platforms, eval platforms, gateways
with analytics, and prompt-management tools. Entries are public products/projects
catalogued with links — no third-party code is vendored here.

Each entry records: name, vendor, category, whether it is open-source and/or
self-hostable, license, a short note, and a link. "Open source" here means the
core is source-available and self-hostable; the exact license string is recorded
so you can judge (some are Elastic-2.0 / BSL rather than OSI-approved). Specs
reflect public info at time of writing — verify against the source. Uncertain
entries are omitted rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    tracing = "tracing"
    eval_platform = "eval_platform"
    gateway_analytics = "gateway_analytics"
    prompt_mgmt = "prompt_mgmt"

    @property
    def label(self) -> str:
        return {
            "tracing": "Tracing & Monitoring",
            "eval_platform": "Evaluation Platforms",
            "gateway_analytics": "Gateways with Analytics",
            "prompt_mgmt": "Prompt Management & Experimentation",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    vendor: str
    category: Category
    license: str               # "proprietary" for closed platforms
    open_source: bool = False   # core is source-available + self-hostable
    self_host: bool = False
    note: str = ""
    repo: str = ""
    homepage: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public LLM observability tools (links only).
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Tracing & monitoring ---
    Tool("Langfuse", "Langfuse", Category.tracing, "MIT (core)",
         open_source=True, self_host=True, repo="https://github.com/langfuse/langfuse",
         note="Open-source tracing, evals, prompt mgmt, and metrics.",
         tags=("tracing", "evals", "popular")),
    Tool("Arize Phoenix", "Arize AI", Category.tracing, "Elastic-2.0",
         open_source=True, self_host=True, repo="https://github.com/Arize-ai/phoenix",
         note="OTel-based tracing + evaluation, runs locally or self-hosted.",
         tags=("otel", "evals")),
    Tool("Weave", "Weights & Biases", Category.tracing, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/wandb/weave",
         note="Toolkit for tracking/evaluating LLM apps (by W&B).",
         tags=("tracing", "wandb")),
    Tool("Opik", "Comet", Category.tracing, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/comet-ml/opik",
         note="Open-source tracing + evaluation, self-host or hosted.",
         tags=("tracing", "evals")),
    Tool("Laminar", "Laminar (lmnr)", Category.tracing, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/lmnr-ai/lmnr",
         note="Open-source tracing/analytics built on OTel + ClickHouse.",
         tags=("otel", "rust")),
    Tool("OpenLIT", "OpenLIT", Category.tracing, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/openlit/openlit",
         note="OpenTelemetry-native GenAI observability + GPU/cost monitoring.",
         tags=("otel", "cost")),
    Tool("OpenLLMetry", "Traceloop", Category.tracing, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/traceloop/openllmetry",
         note="OpenTelemetry instrumentation for LLM apps (vendor-neutral).",
         tags=("otel", "instrumentation")),
    Tool("Pydantic Logfire", "Pydantic", Category.tracing, "proprietary (OSS SDK)",
         note="OTel-based observability platform with first-class LLM support.",
         homepage="https://pydantic.dev/logfire", tags=("otel", "python")),
    Tool("LangSmith", "LangChain", Category.tracing, "proprietary",
         note="Hosted tracing, evals, and monitoring (works with/without LangChain).",
         homepage="https://www.langchain.com/langsmith", tags=("hosted", "evals")),
    Tool("Datadog LLM Observability", "Datadog", Category.tracing, "proprietary",
         note="LLM tracing/monitoring inside the Datadog platform.",
         homepage="https://www.datadoghq.com/product/llm-observability",
         tags=("apm", "enterprise")),

    # --- Evaluation platforms ---
    Tool("Braintrust", "Braintrust", Category.eval_platform, "proprietary (OSS SDK)",
         note="Eval, prompt playground, and logging for AI products.",
         homepage="https://www.braintrust.dev", tags=("evals", "playground")),
    Tool("HoneyHive", "HoneyHive", Category.eval_platform, "proprietary",
         note="Evaluation, tracing, and dataset curation for AI teams.",
         homepage="https://www.honeyhive.ai", tags=("evals", "datasets")),
    Tool("Galileo", "Galileo", Category.eval_platform, "proprietary",
         note="Evaluation + guardrails + observability for GenAI.",
         homepage="https://www.galileo.ai", tags=("evals", "guardrails")),
    Tool("Maxim AI", "Maxim", Category.eval_platform, "proprietary",
         note="Simulation, evaluation, and observability platform.",
         homepage="https://www.getmaxim.ai", tags=("evals", "simulation")),

    # --- Gateways with analytics ---
    Tool("Helicone", "Helicone", Category.gateway_analytics, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/Helicone/helicone",
         note="Proxy/gateway that logs, caches, and analyzes LLM calls.",
         tags=("proxy", "caching", "cost")),
    Tool("Portkey Gateway", "Portkey", Category.gateway_analytics, "MIT (gateway)",
         open_source=True, self_host=True, repo="https://github.com/Portkey-AI/gateway",
         note="Open-source AI gateway + observability over 250+ models.",
         tags=("gateway", "routing")),
    Tool("Kong AI Gateway", "Kong", Category.gateway_analytics, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/Kong/kong",
         note="AI plugins on the Kong gateway: routing, metrics, governance.",
         tags=("gateway", "enterprise")),
    Tool("Cloudflare AI Gateway", "Cloudflare", Category.gateway_analytics, "proprietary",
         note="Edge gateway with caching, rate-limiting, and analytics.",
         homepage="https://developers.cloudflare.com/ai-gateway", tags=("edge", "caching")),

    # --- Prompt management & experimentation ---
    Tool("Lunary", "Lunary", Category.prompt_mgmt, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/lunary-ai/lunary",
         note="Open-source logging, prompt templates, and evals.",
         tags=("prompts", "logging")),
    Tool("Agenta", "Agenta", Category.prompt_mgmt, "MIT",
         open_source=True, self_host=True, repo="https://github.com/Agenta-AI/agenta",
         note="Open-source prompt engineering + evaluation platform.",
         tags=("prompts", "evals")),
    Tool("PromptLayer", "PromptLayer", Category.prompt_mgmt, "proprietary",
         note="Prompt registry, logging, and A/B testing.",
         homepage="https://www.promptlayer.com", tags=("prompts", "registry")),
    Tool("Literal AI", "Literal AI (Chainlit)", Category.prompt_mgmt, "proprietary",
         note="Observability + prompt mgmt + evals for LLM apps.",
         homepage="https://www.literalai.com", tags=("prompts", "evals")),
    Tool("Humanloop", "Humanloop", Category.prompt_mgmt, "proprietary",
         note="Prompt management, evaluation, and monitoring for teams.",
         homepage="https://humanloop.com", tags=("prompts", "collaboration")),
    Tool("Vellum", "Vellum", Category.prompt_mgmt, "proprietary",
         note="Prompt engineering, evaluation, and workflow tooling.",
         homepage="https://www.vellum.ai", tags=("prompts", "workflows")),
]
