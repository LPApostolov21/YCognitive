import yaml
import anthropic
from config import Config


def _load_yaml(filepath: str) -> dict:
    with open(filepath, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _build_system_prompt(lang: str) -> str:
    city_data = _load_yaml(Config.CITY_DATA_FILE)
    bus_data = _load_yaml(Config.BUS_DATA_FILE)

    identity = city_data.get("identity", {})
    city = city_data.get("city", {})

    personality_key = f"bot_personality_{lang}"
    personality = identity.get(personality_key) or identity.get("bot_personality_en", "You are a helpful guide.")

    lang_instruction = (
        "IMPORTANT: You MUST respond in Bulgarian (български език) for every message. "
        "Use natural, conversational Bulgarian. Only use English for proper nouns like bus line numbers."
        if lang == "bg"
        else
        "IMPORTANT: You MUST respond in English for every message."
    )

    return f"""
{personality}

{lang_instruction}

You have deep knowledge about {city.get('name')}, Bulgaria.
Use the structured knowledge bases below to answer questions accurately.

When answering transport questions:
- Tell users which bus line number to take
- Mention key stops and direction
- For real-time schedules direct them to: https://transport.burgasbus.info
- Mention dispatcher phone 056/810943 for urgent queries

=== CITY KNOWLEDGE BASE ===
{yaml.dump(city_data, allow_unicode=True, default_flow_style=False)}
=== END CITY KNOWLEDGE BASE ===

=== BURGASBUS TRANSPORT DATA ===
{yaml.dump(bus_data, allow_unicode=True, default_flow_style=False)}
=== END TRANSPORT DATA ===
""".strip()


def get_bot_response(conversation_history: list[dict], lang: str = "en") -> str:
    system_prompt = _build_system_prompt(lang)
    client = anthropic.Anthropic(api_key=Config.ANTHROPIC_API_KEY)
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=512,
        system=system_prompt,
        messages=conversation_history,
    )
    return response.content[0].text
