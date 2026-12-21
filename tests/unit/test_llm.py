from app.llm.prompt_builder import build_prompt
from app.llm.llm_client import llm_client


def test_build_prompt():
    
    user_query = "What is Python used for?"
    document_context = "Python is used for data science and automation."

    messages = build_prompt(user_query, document_context)

    assert len(messages) == 2
    assert messages[0]['role'] == 'system'
    assert messages[1]['role'] == 'user'

    assert user_query in messages[1]['content']
    assert document_context in messages[1]['content']


def test_llm_client():

    messages = build_prompt(
        "What is Python ?",
        "Python is programming lang.Python is used for data science and automation.it is  really useful lang. it is widely use for ml and ai field and also use in ai automation."
    )

    answer = llm_client(messages, provider= "groq")

    print(answer)

    assert isinstance(answer, str)
    assert len(answer) > 0

test_llm_client()