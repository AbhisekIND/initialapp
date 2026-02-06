from app.ai.prompt_template import build_prompt
from app.services.scoring import ScoreInput, ScoreResult


def build_explanation(data: ScoreInput, score: ScoreResult, sector_context: str) -> str:
    prompt = build_prompt(data=data, score=score, sector_context=sector_context)
    return (
        "LLM explanation placeholder. Send the following prompt to your LLM provider:"
        f"\n\n{prompt}"
    )
