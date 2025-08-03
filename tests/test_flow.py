from agents.controller import make_controller

def test_happy_path():
    answer = make_controller().handle_query(
        "What did WHO publish about aspartame safety in 2023?"
    )
    assert "- " in answer            # at least one Markdown bullet
