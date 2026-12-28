"""Demo LCEL"""
from py_applied_ai_langchain.core.llm import get_llm
from py_applied_ai_langchain.config.settings import settings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda

llm = get_llm()


def demo_simple_chain() -> None:
    """Cadena Simple"""
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system",
             "Eres un experto em {tema}. Responde de fomra concisa, máximo 3 oracions"),
            ("human", "{pregunta}")
        ]
    )

    parser = StrOutputParser()

    chain = prompt | llm | parser

    response = chain.invoke({
        "tema": "Python",
        "pregunta": "Que es un decorador?"
    })

    print("Simple change")
    print(response)
    print()


def demo_steps_inspections() -> None:
    """Invoca cada componente"""
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Eres un asistente técnico"),
        ("human", "{pregunta}")
    ])

    parser = StrOutputParser()

    input_message = {"pregunta": "¿qué es una API Rest?"}

    messages = prompt.invoke(input_message)

    print("\nPASO 1 - PROMPT OUTPUT")
    print(f"Tipo: {type(messages).__name__}")
    print(f"Mensajes: {messages.messages}")

    ai_message = llm.invoke(messages)
    print("\nPASO 2 - LLM OUTPUT")
    print(f"Tipo: {type(ai_message).__name__}")
    print(f"AIMessage: {ai_message}")
    print(f"Contenido: {ai_message.content[:100]}...")

    text = parser.invoke(ai_message)
    print("\nPASO 3 - PARSER OUTPUT")
    print(f"Tipo: {type(text).__name__}")
    print(f"Texto: {text[:100]}...")


def demo_batch() -> None:
    """Batch method"""
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Clasifica el sentimiento. Responde SOLO: POSITIVO, NEGAVTIVO o NEUTRO"),
        ("human", "{text}")
    ])

    parser = StrOutputParser()

    chain = prompt | llm | parser

    inputs = [
        {"text": "Me encanta este framework, es increible."},
        {"text": "El servidor estuvo caído 3 horas !! es inaceptable"},
        {"text": "La versión 2.0 ya está disponible"},
        {"text": "Perdí todos mis datos por un bug crpitic."}
    ]

    results = chain.batch(inputs)

    print("BATCH PROCESSING")
    for input_message, result in zip(inputs, results):
        print(f"[{result}] {input_message['text'][:50]}...")


def demo_streaming() -> None:
    """Metodo straming"""
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Explcia conceptos técnicos de forma clara"),
        ("human", "Explica quen es {text} en 2 parrafos")
    ])

    parser = StrOutputParser()

    chain = prompt | llm | parser

    print("STREAMING EN TIEMPO REAL")
    print("IA: ", end="", flush=True)

    for chunk in chain.stream({"text": "La ventana de contexto en LLMs"}):
        print(chunk, end="", flush=True)

    print("\n")


def demo_passthrough() -> None:
    def search_context(question: str) -> str:
        contexts = {
            "python": "Python fue creado por Guido Van Rossum en 1991.",
            "langchain": "Langchain es un framework para aplicaciones con LLMs.",
            "devtalles": "Es una plataforma moderna con instructores cools"
        }

        for keyword, ctx in contexts.items():
            if keyword.lower() in question.lower():
                return ctx

        return "No se encontro contexto relevante"

    retriever = RunnableLambda(search_context)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "Responde usando este contexto: \n{context}"),
        ("human", "{question}")
    ])

    parser = StrOutputParser()

    chain = (
        {
            "context": retriever,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | parser
    )

    response = chain.invoke("Qué es Python?")

    print("PASSTHROUGH DEMO: ")
    print(response)
    print("\n")


if __name__ == "__main__":
    print("-"*60)
    print("Langchain LCEL - Foundamentos")
    # demo_simple_chain()
    # demo_steps_inspections()
    # demo_batch()
    # demo_streaming()
    demo_passthrough()
    print("-"*60)
