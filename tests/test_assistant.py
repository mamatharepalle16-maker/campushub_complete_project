from utils.assistant import answer_question
def test_finds_relevant_faq():
    faqs=[{"question":"How can I track my assignments?","answer":"Use the assignments page."}]
    answer,score=answer_question("Where do I track assignment tasks?",faqs)
    assert answer=="Use the assignments page."
    assert score>=0
