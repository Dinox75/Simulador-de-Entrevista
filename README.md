# Simulador de Entrevista de Emprego

Projeto educacional em Python para praticar respostas de entrevista no terminal, em português. Não é uma ferramenta de seleção ou avaliação de candidatos.

## Começar

Requer Python 3.10 ou superior. Não precisa instalar dependências.

```bash
python entrevista.py
```

O treino traz cinco temas: apresentação, experiência, competência, desenvolvimento e motivação. Cada pergunta tem uma dica prática; Enter pula e Ctrl+C encerra. O resumo mostra os temas praticados e os que ficaram pendentes, sem dar notas.

**Exemplo de treino:** ao contar uma experiência, explique o problema, qual foi sua parte, o que você fez e como confirmou o resultado. Use números só quando puder sustentá-los.

## Privacidade

A aplicação não pede CPF, RG, endereço ou contato, não grava respostas e não realiza chamadas de rede. Use exemplos fictícios ou anonimizados e evite informações de terceiros ou da sua empresa. O terminal pode exibir o texto que você digita.

## Testes

```bash
python -m unittest discover -s tests -v
```
