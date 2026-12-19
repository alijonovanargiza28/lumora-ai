from app.main import conversation_title

def test_titles_are_compact_and_preserve_topic():
    assert conversation_title("Could you explain PostgreSQL indexes and query optimization in detail?") == "explain PostgreSQL indexes and query optimization"
    assert conversation_title("Summarize the document. Respond in English.") == "Summarize the document"
    assert conversation_title("한국어 문서의 데이터베이스 구조를 설명해 주세요") == "한국어 문서의 데이터베이스 구조를 설명해 주세요"
    assert conversation_title("Iltimos, ma'lumotlar bazasini tushuntiring") == "Iltimos, ma'lumotlar bazasini tushuntiring"
    assert conversation_title("!? ") == "New chat"
    assert len(conversation_title("a" * 100)) <= 56
