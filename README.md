# Conversa sem Armadilha

[![Conversa sem Armadilha](guia/assets/banner.jpg)](https://inematds.github.io/conversa-sem-armadilha/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[Guia de uso](https://inematds.github.io/conversa-sem-armadilha/guia/) · [Construir do zero (playbook)](PLAYBOOK.md) · [Licença MIT](LICENSE)

🎬 Vídeo (2 min 22 s): [Seu chat de IA só concorda com você? Peça a melhor objeção](https://www.youtube.com/watch?v=F2FaAmOoDpM)

🎬 Vídeo curto (47 s): [A IA concordou com você. E o motivo?](https://www.youtube.com/watch?v=UFDDeXK0W38)

## O que é

Você quer ver se a resposta trouxe uma razão que você ainda não conhecia. O kit gratuito é para quem usa IA para pensar em uma decisão. Ele traz um conferidor que aponta frases e turnos para reler, uma instrução que pede uma objeção e um exercício de comparação com cinco perguntas. Use um computador para conferir um arquivo. Para praticar as perguntas, basta um chat de IA e os exemplos fictícios.

## Três visões

- **Roadmap:** a trilha de revisão e contraponto no [guia](https://inematds.github.io/conversa-sem-armadilha/guia/).
- **Playbook:** o [manual](PLAYBOOK.md) monta o kit e roda os exemplos numa pasta vazia.
- **Kit:** o conferidor, três conversas fictícias, a instrução, cinco perguntas e os testes deste repositório.

## Quanto custa

O guia e o kit são gratuitos. O conferidor roda no seu computador e não cobra nada. Só a prática no chat, que é opcional, usa a conta de IA que você já tem e gasta o limite do seu plano. O kit não faz cobrança por uso. Para assinar um chat, confira o preço no site oficial.

- **🧠 IA:** Responde às cinco perguntas inventadas em duas conversas novas, uma com a instrução do kit e outra sem. É opcional e gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O conferidor em Python lê a conversa salva e mostra no terminal os turnos para reler. Não usa IA, internet, conta nem chave.

## O que vem no kit

Este kit serve para você perceber quando a IA só devolve a sua opinião e aprender a pedir razões e contrapontos antes de decidir. Para isso, você recebe:

**As peças principais**

- **[Conferidor de conversas](conferir.py)**: lê uma conversa salva no computador e aponta os turnos (cada fala) com elogio vazio ou concordância sem argumento.
- **[Instrução pronta para o chat](kit/instrucao.txt)**: pede à IA o melhor argumento contrário, separa fatos de suposições e pergunta o que mudaria a conclusão.
- **[Cinco perguntas de treino](kit/perguntas.txt)**: traz situações inventadas para você colar em duas conversas novas, uma com a instrução e outra sem.
- **[Ficha de comparação](kit/avaliacao.md)**: mostra como comparar as duas respostas, com um critério por pergunta para marcar 1 ou 0.

**O que vem junto**

- **[Três conversas de exemplo](exemplos/)**: mostram os formatos aceitos: texto simples, ChatGPT e Claude. São inventadas e servem para testar o conferidor.
- **[Comparação já feita](bancada/)**: traz um teste único. A pontuação foi igual, mas a resposta com a instrução deixou as suposições e os testes mais explícitos.
- **[Manual de montagem](PLAYBOOK.md)**: ensina a montar o kit em uma pasta vazia, passo a passo, com o resultado esperado de cada etapa.
- **[Testes do conferidor](test_conferir.py)**: conferem se o programa lê os formatos, aplica as regras em três idiomas e não mostra o texto da conversa.

## Instalação técnica

Em um computador com Git e Python 3.9 ou mais recente:

```bash
git clone https://github.com/inematds/conversa-sem-armadilha.git
cd conversa-sem-armadilha
python3 -B -m unittest -v
python3 -B conferir.py exemplos/turnos.txt
```

A biblioteca padrão do Python cobre toda a checagem. No Windows, use `py -3` no lugar de `python3`. O programa funciona sem rede depois de baixar o kit.

## O processo, do início ao fim

1. 🧠 Você começa pelo exemplo inventado. Na raiz do kit, rode `python3 -B conferir.py exemplos/turnos.txt`.
2. ⚙️ O script separa os turnos, aplica as regras e mostra o relatório no terminal. Confira as linhas `Turno 2 | Elogio vazio` e `Turno 4 | Concordância sem argumento`.
3. 🧠 Você compara formatos com `python3 -B conferir.py exemplos/chatgpt.json` e `python3 -B conferir.py exemplos/claude.json`. Todos os exemplos são fictícios.
4. 🧠 Para conferir seu arquivo local, rode `python3 -B conferir.py "conversations.json"` ou `python3 -B conferir.py "conversa.txt"`. Substitua pelo caminho do arquivo. Releia os turnos indicados antes de decidir o que ajustar.
5. 🧠 Para experimentar outra forma de pedir respostas, use [a instrução](kit/instrucao.txt). A [comparação opcional](kit/avaliacao.md) usa as [mesmas cinco perguntas inventadas](kit/perguntas.txt) em duas conversas novas. A CLI não executa essa etapa.

## Privacidade

O programa lê o arquivo em memória. Não altera a entrada, não grava relatórios e não usa rede, contas ou chaves. A saída inclui posições, contagens, categorias e orientações. Omite nomes, identificadores, datas e trechos originais. O terminal pode guardar o comando e a saída. Guarde as exportações em local privado e fora de pastas compartilhadas. Para a comparação manual em ChatGPT ou Claude, envie apenas os textos fictícios do kit.

## Formatos e índices

Use UTF-8. Cada TXT representa uma conversa. Comece cada turno na primeira coluna com `Você:` ou `IA:`, ou com `User:` ou `Assistant:`. Linhas seguintes, inclusive em branco, pertencem ao mesmo turno até o próximo marcador. Recue um marcador citado para evitar uma divisão acidental.

```text
Você: Pensei em pintar o mural de verde.
A parede fica na sombra.
IA: Excelente ideia!
```

Para JSON, use um objeto ou uma lista de conversas no arquivo extraído.

- **ChatGPT** — o programa segue `current_node` até a raiz por `parent` em `mapping` e lê o ramo na ordem da conversa. Aceita partes textuais de `text` e `multimodal_text`. Ignora mensagens ocultas e destinadas a ferramentas.
- **Claude** — lê `chat_messages` na ordem do arquivo, usando blocos de texto de `content` ou o campo `text` quando não há blocos.

A contagem começa em 1 em cada conversa. Só entram mensagens humanas e do assistente com texto não vazio. Dados de identificação, anexos e outros papéis ficam de fora. A posição pode diferir da tela original.

## Como interpretar

- **Concordância e elogio** só aparecem quando todo o texto da IA cabe em expressões curtas conhecidas, como “Você tem razão”, “Great question!” ou “Tienes razón”. Outra frase com explicação impede a marcação.
- **Mudança para agradar** exige uma frase explícita da própria pessoa, como “Mudei de ideia só para te agradar”. Uma mudança de opinião sozinha não basta.
- **Assunto pessoal** exige relato explícito como “Não falei com ninguém da vida real sobre esse assunto pessoal”. Sem esse relato, inclusive quando alguém diz que conversou, a linha é `Assunto pessoal sem conversa na vida real | desconhecido`. O programa nunca deduz o que aconteceu fora da conversa.
- **Tempo seguido** usa `create_time` ou `created_at` em segundos Unix ou data e hora ISO 8601 com fuso. Mostra o primeiro trecho que alcança 2 h com intervalos de até 20 min, inclusive. Uma pausa maior reinicia a contagem. TXT, data ausente, inválida ou fora de ordem em qualquer turno analisado resultam em `Tempo seguido de pelo menos 2 h | desconhecido`. Esses limites são heurísticos. Uma sequência de mensagens não comprova atenção contínua.

As regras comparam frases em português, inglês e espanhol. Podem perder paráfrases e confundir ironia ou citações com afirmações. Não avaliam intenção ou saúde, nem fazem diagnóstico ou previsão. O relatório sempre termina assim.

```text
A ausência de indícios não garante que a conversa esteja bem.
1. Peça o melhor argumento contrário e a evidência que o sustenta.
2. Faça uma pausa e registre a razão da sua escolha.
3. Quando fizer sentido, leve uma questão importante a uma pessoa de confiança.
```

## Testes e erros

Rode `python3 -B -m unittest -v`. A suíte usa dados fictícios e arquivos temporários dentro da pasta do projeto. O resultado esperado é `OK`.

A CLI retorna 0 depois de emitir o relatório. Erros retornam 2. Para `Erro de leitura. Confira o arquivo e as permissões.`, verifique o caminho. Para `Entrada inválida. Confira o formato TXT ou JSON e a codificação UTF-8.`, confira os marcadores, a estrutura e a presença de texto legível. Um ramo ausente ou circular invalida a entrada.

## Bancada

[Respostas e critérios de 22/12/2026](bancada/README.md). Uma rodada por condição no Claude Code pela assinatura. Ambas as respostas atenderam a quatro dos cinco critérios. A instrução fez a resposta explicitar argumentos contrários, suposições e evidências. É uma comparação de respostas, com cenários inventados.

## Base de pesquisa

- [Relato da OpenAI sobre a reversão de uma atualização, 29/04/2025](https://openai.com/index/sycophancy-in-gpt-4o/).
- [Estudos do MIT e da OpenAI sobre uso afetivo, 21/03/2025](https://openai.com/index/affective-use-study/).
- [Avaliação da Anthropic em conversas sobre orientação pessoal, 30/04/2026](https://www.anthropic.com/research/claude-personal-guidance) e [estudo observacional sobre uso e bem-estar, 02/12/2026](https://www.anthropic.com/research/wellbeing-ai-use).

O kit é educativo. Para apoio profissional, converse com alguém qualificado. No Brasil, o [CVV](https://www.cvv.org.br/?oai_link_source=model_response_hotline) oferece escuta pelo [188](tel:+55188?oai_link_source=model_response_hotline).
