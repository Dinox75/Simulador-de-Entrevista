"""Treino individual de entrevista no terminal, sem armazenamento."""

PERGUNTAS = (
    ("Apresentação", "Como você se apresentaria para a vaga?",
     "Conecte seu momento profissional a uma habilidade útil para a vaga."),
    ("Experiência", "Conte uma experiência ou projeto relevante.",
     "Explique a situação, sua responsabilidade, o que fez e o resultado."),
    ("Competência", "Que habilidade sua ajudou a resolver um problema?",
     "Dê um exemplo específico em vez de usar só adjetivos."),
    ("Desenvolvimento", "O que você está aprendendo ou quer melhorar?",
     "Diga qual passo concreto está tomando para evoluir."),
    ("Motivação", "Por que esta oportunidade faz sentido para você?",
     "Relacione a vaga aos seus objetivos e diga como pode contribuir."),
)


def simular(ler=input, escrever=print):
    escrever("Simulador de entrevista | treino individual")
    escrever("Use exemplos fictícios ou anonimizados. Não informe documentos nem contatos.")
    escrever("Pressione Enter para pular uma pergunta ou Ctrl+C para encerrar.")
    respondidas = []
    try:
        for tema, pergunta, dica in PERGUNTAS:
            escrever(f"\n{tema}")
            resposta = ler(f"{pergunta}\n> ").strip()
            if resposta:
                respondidas.append(tema)
            escrever(f"Dica: {dica}")
    except (EOFError, KeyboardInterrupt):
        escrever("\nTreino encerrado.")
        return 0

    escrever(f"\nResumo: {len(respondidas)}/{len(PERGUNTAS)} perguntas praticadas.")
    pendentes = [tema for tema, _, _ in PERGUNTAS if tema not in respondidas]
    if pendentes:
        escrever("Temas para retomar: " + ", ".join(pendentes) + ".")
    escrever("As respostas não são classificadas nem gravadas pelo aplicativo.")
    return 0


if __name__ == "__main__":
    raise SystemExit(simular())
