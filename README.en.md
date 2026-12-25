# Conversa sem Armadilha

[![Conversa sem Armadilha](guia/assets/banner-en.jpg)](https://inematds.github.io/conversa-sem-armadilha/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[User guide](https://inematds.github.io/conversa-sem-armadilha/guia/en/) · [Build from scratch (playbook)](PLAYBOOK.en.md) · [MIT License](LICENSE)

🎬 Video (2 min 22 s, in Portuguese): [Does your AI chat just agree with you? Ask for its strongest objection](https://www.youtube.com/watch?v=F2FaAmOoDpM)

🎬 Short video (47 s, in Portuguese): [The AI agreed with you. But what was the reason?](https://www.youtube.com/watch?v=UFDDeXK0W38)

## What it is

You want to see whether the answer gave you a reason you hadn’t considered before. This free kit is for anyone who uses AI to think through a decision. It includes a checker that flags phrases and turns to reread, a prompt that asks for a counterargument, and a comparison exercise with five questions. Use a computer to check a file. To practice with the questions, all you need is an AI chat and the fictional examples. The examples, comparison instructions, questions and CLI output are in Portuguese.

## Three views

- **Roadmap** — follow the steps for reviewing a conversation and asking for a counterargument in the [guide](https://inematds.github.io/conversa-sem-armadilha/guia/en/).
- **Playbook** — use the [manual](PLAYBOOK.en.md) to build the kit and run the examples in an empty folder.
- **Kit** — the checker, three fictional conversations, the prompt, five questions, and the tests in this repository.

## How much it costs

The guide and the kit are free. The checker runs on your computer and costs nothing. Only the chat practice, which is optional, uses the AI account you already have and counts against your plan's limit. The kit doesn't charge for usage. To subscribe to a chat, check the price on the official website.

- **🧠 AI:** Answers the five made-up questions in two new conversations, one with the kit's prompt and one without. It's optional and counts against your plan's limit.
- **⚙️ Software, no AI:** The Python checker reads the saved conversation and shows the turns to reread in the terminal. It doesn't use AI, the internet, an account, or a key.

## What’s in the kit

This kit helps you spot when AI is just echoing your opinion and learn to ask for reasons and objections before you decide. Here’s what you get:

**The main parts**

- **[Local conversation checker](conferir.py)**: reads a conversation saved on your computer and flags turns with empty praise or agreement without a reason.
- **[Ready-to-use prompt](kit/instrucao.txt)**: asks the AI for its strongest objection, to separate facts from assumptions, and to say what would change the conclusion.
- **[Five practice questions](kit/perguntas.txt)**: gives you made-up scenarios to paste into two new conversations, using the prompt in just one of them.
- **[Comparison worksheet (in Portuguese)](kit/avaliacao.md)**: shows you how to compare the two answers, with one criterion per question for scoring it as 1 or 0.

**What else is included**

- **[Three sample conversations](exemplos/)**: give you made-up conversations in the three supported formats so you can test the local checker with plain text, ChatGPT, and Claude exports.
- **[Completed comparison](bancada/)**: shows one test where both answers earned the same score, but the answer with the prompt spelled out its assumptions and how to test them more clearly.
- **[Setup guide](PLAYBOOK.en.md)**: walks you through setting up the kit in an empty folder and shows what to expect at each step.
- **[Tests for the local checker](test_conferir.py)**: verify that the program reads the supported formats, applies the rules in three languages, and keeps the conversation text out of the report.

## Installation

On a computer with Git and Python 3.9 or later, run the following commands.

```bash
git clone https://github.com/inematds/conversa-sem-armadilha.git
cd conversa-sem-armadilha
python3 -B -m unittest -v
python3 -B conferir.py exemplos/turnos.txt
```

The checker uses only Python’s standard library. On Windows, use `py -3` in place of `python3`. The program works offline after you download the kit.

## The process from start to finish

1. 🧠 Start with the fictional example. From the kit’s root directory, run `python3 -B conferir.py exemplos/turnos.txt`.
2. ⚙️ The script separates the turns, applies the rules, and displays the report in the terminal. Look for the lines `Turno 2 | Elogio vazio` and `Turno 4 | Concordância sem argumento`.
3. 🧠 Compare formats with `python3 -B conferir.py exemplos/chatgpt.json` and `python3 -B conferir.py exemplos/claude.json`. All examples are fictional.
4. 🧠 To check a local file, run `python3 -B conferir.py "conversations.json"` or `python3 -B conferir.py "conversa.txt"`. Replace the filename with the path to your file. Reread the flagged turns before deciding what to adjust.
5. 🧠 To try a different way of asking for answers, use [the prompt](kit/instrucao.txt). The [optional comparison](kit/avaliacao.md) uses the [same five fictional questions](kit/perguntas.txt) in two new conversations. Run this step manually.

## Privacy

The program reads the file into memory. It leaves the input file untouched and runs without saving reports or using a network connection, accounts, or keys. The output includes turn positions, counts, categories, and guidance. It omits names, IDs, dates, and excerpts from the original conversation. Your terminal may retain the command and its output. Keep your exports in a private location outside shared folders. For the manual comparison in ChatGPT or Claude, submit only the fictional texts from the kit.

## Formats and turn numbering

Use UTF-8. Each TXT file represents one conversation. Start each turn in the first column with `Você:` or `IA:`, or with `User:` or `Assistant:`. Subsequent lines, including blank lines, belong to the same turn until the next marker. Indent quoted markers to avoid accidentally splitting a turn.

```text
Você: Pensei em pintar o mural de verde.
A parede fica na sombra.
IA: Excelente ideia!
```

For JSON, use an object or a list of conversations in the extracted file.

- **ChatGPT** — the program follows `parent` links in `mapping` from `current_node` to the root and reads the branch in conversation order. It accepts text portions of `text` and `multimodal_text`. It skips hidden messages and messages addressed to tools.
- **Claude** — the program reads `chat_messages` in file order, using text blocks from `content` or the `text` field when there are no blocks.

Turn numbering starts at 1 in each conversation. Only user and assistant messages with nonempty text count. The program skips identifying data, attachments, and messages with other roles. Turn positions may differ from those shown in the original chat.

## How to interpret the report

- **Agreement and praise** are flagged only when the AI’s entire response consists of recognized short phrases such as “Você tem razão,” “Great question!” or “Tienes razón.” An additional sentence that gives an explanation prevents the flag.
- **Changing your mind to please someone** requires an explicit statement from the person, such as “Mudei de ideia só para te agradar”. A change of opinion alone is insufficient.
- **Personal topics** require an explicit statement such as “Não falei com ninguém da vida real sobre esse assunto pessoal”. Without that statement, the report shows `Assunto pessoal sem conversa na vida real | desconhecido`, including when someone says they did talk to another person. The program makes no inferences about what happened outside the conversation.
- **Continuous duration** uses `create_time` or `created_at` as Unix time in seconds or an ISO 8601 date and time with a time zone. The report shows the first stretch that reaches 2 hours with gaps of 20 minutes or less. A longer pause resets the count. For TXT files, or if any analyzed turn has a missing, invalid, or out-of-order timestamp, the report shows `Tempo seguido de pelo menos 2 h | desconhecido`. These thresholds are heuristics. A sequence of messages alone cannot establish continuous attention.

The rules match phrases in Portuguese, English, and Spanish. They may miss paraphrases or mistake irony or quotations for direct statements. Their scope is limited to matching text. They cannot assess intent or health, make diagnoses, or predict outcomes. The report always ends with the following text.

```text
A ausência de indícios não garante que a conversa esteja bem.
1. Peça o melhor argumento contrário e a evidência que o sustenta.
2. Faça uma pausa e registre a razão da sua escolha.
3. Quando fizer sentido, leve uma questão importante a uma pessoa de confiança.
```

## Tests and errors

Run `python3 -B -m unittest -v`. The test suite uses fictional data and temporary files inside the project folder. The expected result is `OK`.

The CLI returns 0 after displaying the report. It returns 2 on errors. If you see `Erro de leitura. Confira o arquivo e as permissões.`, check the file path. If you see `Entrada inválida. Confira o formato TXT ou JSON e a codificação UTF-8.`, check the turn markers, file structure, and whether the file contains readable text. A missing or circular branch makes the input invalid.

## Response comparison

[Responses and criteria from December 22, 2026](bancada/README.md). Each condition was run once in Claude Code using a subscription. Both responses met four of the five criteria. The prompt led the response to spell out counterarguments, assumptions, and evidence. The comparison used fictional scenarios.

## Research background

- [OpenAI’s account of rolling back an update, April 29, 2025](https://openai.com/index/sycophancy-in-gpt-4o/).
- [MIT and OpenAI studies on affective use, March 21, 2025](https://openai.com/index/affective-use-study/).
- [Anthropic’s evaluation of personal guidance conversations, April 30, 2026](https://www.anthropic.com/research/claude-personal-guidance) and [observational study on use and well-being, December 2, 2026](https://www.anthropic.com/research/wellbeing-ai-use).

The kit is educational. For professional support, talk to a qualified professional. In Brazil, [CVV](https://www.cvv.org.br/?oai_link_source=model_response_hotline) offers a listening service at [188](tel:+55188?oai_link_source=model_response_hotline).