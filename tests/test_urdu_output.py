import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from backend.app import _clean_markdown_bold, _prepare_tts_text, app  # noqa: E402
from backend.i18n import t  # noqa: E402
from backend.main import build_local_plan  # noqa: E402
from backend.services.syllabus_service import (  # noqa: E402
    _complete_source_fact,
    build_topic_material,
    _build_profile_mcq_block,
    _topic_profile_ur,
    _urdu_label,
    localize_topic_name,
)


def test_urdu_topic_name_is_localized_before_rendering():
    topic = "Introduction To Computer - Input / Output devices"
    localized = localize_topic_name(topic, language="ur")

    assert localized != topic
    assert "Input" not in localized
    assert "Output" not in localized
    assert any("\u0600" <= char <= "\u06ff" for char in localized)


def test_markdown_stars_are_removed_from_urdu_display_and_tts():
    text = "- **بنیادی نکتہ:** کمپیوٹر معلومات قبول کرتا ہے۔"

    assert "*" not in _clean_markdown_bold(text)
    assert "*" not in _prepare_tts_text(text, "ur")


def test_urdu_plan_keeps_english_retrieval_key_but_removes_visible_stars():
    plan = build_local_plan("B1", 1, "B1 Computer", language="ur")
    day = plan["days"][0]

    assert day["source_topic"].startswith("Introduction To Computer")
    assert any("\u0600" <= char <= "\u06ff" for char in day["topic"])
    assert all(
        "*" not in str(day[field])
        for field in ("topic", "description", "theory_short", "theory_long", "tricks")
    )


def test_urdu_mcqs_are_unique_and_do_not_keep_common_english_wording():
    subject = _urdu_label("Introduction To Computer")
    subtopic = _urdu_label("Application Software and System Software")
    profile = _topic_profile_ur(subject, subtopic)
    block = _build_profile_mcq_block(profile["concepts"], subtopic, "hard", language="ur")
    questions = [line for line in block.splitlines() if line.startswith("سوال:")]
    option_sets = [
        "\n".join(part.splitlines()[1:5])
        for part in block.split("\n\n")
        if part.strip()
    ]

    assert len(questions) == 10
    assert len(set(questions)) == 10
    assert len(set(option_sets)) == 10
    for english_word in (
        "writing",
        "calculation",
        "physical",
        "allocation",
        "manage",
        "applications",
        "environment",
        "document",
        "game",
        "options",
        "example",
        "work",
        "task",
        "Windows",
    ):
        assert english_word.lower() not in block.lower()


def test_app_urdu_mode_works_without_browser_translation_extension():
    app.config.update(TESTING=True)
    with app.test_client() as client:
        with client.session_transaction() as session:
            session["guest_mode"] = True

        response = client.post("/set-language", json={"lang": "ur"})
        assert response.get_json()["lang"] == "ur"

        page = client.get("/")
        html = page.get_data(as_text=True)

        assert 'lang="ur"' in html
        assert 'dir="rtl"' in html
        assert 'translate="no"' in html
        assert '<meta name="google" content="notranslate">' in html
        assert t("generate_plan", "ur") in html
        assert t("study_days", "ur") in html
        assert ">Generate Study Plan<" not in html


def test_tts_forces_urdu_voice_when_urdu_text_arrives_with_stale_english_mode(monkeypatch):
    captured = {}

    def fake_fallback(text, lang):
        captured["text"] = text
        captured["lang"] = lang
        return ["data:audio/mp3;base64,SUQz"], "test_tts"

    monkeypatch.setattr("backend.app._fallback_tts_segments", fake_fallback)

    app.config.update(TESTING=True)
    with app.test_client() as client:
        response = client.post(
            "/api/text-to-speech",
            json={"text": "یہ اردو آواز کی جانچ ہے۔", "lang": "en"},
        )

    payload = response.get_json()
    assert response.status_code == 200
    assert payload["lang"] == "ur"
    assert captured["lang"] == "ur"


def test_computer_theory_uses_complete_sentences_in_urdu_and_english():
    for language in ("ur", "en"):
        material = build_topic_material(
            "Introduction To Computer - Computer",
            language=language,
        )
        short_lines = [
            line.strip()
            for line in material["theory_short"].splitlines()
            if line.strip()
        ]

        assert short_lines
        assert all("..." not in line for line in short_lines)
        assert all(not line.endswith((" or", " and", " یا", " اور")) for line in short_lines)


def test_incomplete_vector_chunks_are_rejected_for_every_focus_area():
    assert _complete_source_fact(
        "اِن پٹ ڈیوائس معلومات بھیجتی ہے۔ مثال کے طور پر، جیسا کہ",
        "ur",
    ) == "اِن پٹ ڈیوائس معلومات بھیجتی ہے۔"
    assert _complete_source_fact(
        "A computer accepts data and processes it for",
        "en",
    ) == ""


def test_input_and_output_topics_use_complete_facts_in_both_languages():
    for topic in (
        "Introduction To Computer - Input Devices",
        "Introduction To Computer - Output Devices",
    ):
        for language in ("ur", "en"):
            material = build_topic_material(topic, language=language)
            short = material["theory_short"]

            assert "..." not in short
            assert "مثال کے طور پر، جیسا کہ" not in short
            assert "What are" not in short
            assert "کیا ہیں؟" not in short
            assert "not available in the provided source" not in short
            assert "دستیاب نہیں" not in short
