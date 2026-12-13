# Trilha · Planejador de estudos em Python

Tem 45 minutos por dia e uma aula de 50 minutos pela frente? O Trilha organiza as aulas na ordem escolhida, divide o conteúdo entre os dias e indica o minuto em que você deve retomar cada vídeo.

[Ver o cronograma gerado](exemplo.md) · [Contribuir](CONTRIBUTING.md) · [Licença MIT](LICENSE)

## Experimente

Use Python 3.10 ou superior. O programa funciona offline com a biblioteca padrão.

```bash
git clone https://github.com/VinnyFigTerminal/project-open-source-dio.git
cd project-open-source-dio
python trilha.py aulas.txt --inicio 2026-12-11 --minutos 45 --dias-uteis
```

No Windows, você também pode usar `py` no lugar de `python`. Para salvar uma lista de tarefas em Markdown, acrescente `--saida plano.md`. Se esse arquivo já existir, escolha outro nome para preservar seu progresso.

## Monte sua trilha

Edite [aulas.txt](aulas.txt) em UTF-8. Cada linha contém uma duração inteira positiva em minutos, um ponto e vírgula e o título. Linhas vazias ou iniciadas por `#` são ignoradas.

```text
20; Introdução ao Git
50; Branches na prática
20; Primeiro pull request
```

| Data | Conteúdo | Total |
| --- | --- | ---: |
| Sexta, 11/12/2026 | Introdução ao Git e os primeiros 25 minutos de Branches | 45 min |
| Segunda, 14/12/2026 | Branches do minuto 25 ao 50 e Primeiro pull request | 45 min |

O programa preenche o tempo disponível antes de avançar a data. Preservar a sequência evita colocar um exercício antes da aula que explica o conteúdo.

| Opção | Padrão | Efeito |
| --- | --- | --- |
| `--inicio` | Hoje | Define a primeira data em AAAA-MM-DD |
| `--minutos` | 45 | Limita o tempo diário |
| `--dias-uteis` | Desativada | Pula sábado e domingo. Feriados continuam no calendário |
| `--saida` | Terminal | Cria um arquivo com caixas de seleção |

## Desenvolvimento

O [programa](trilha.py) separa leitura, planejamento e formatação. Rode `python -m unittest -v` na raiz para executar os [testes](test_trilha.py). A suíte verifica entradas inválidas, retomada entre dias, proteção de arquivos e conservação do tempo total para 100 limites diários diferentes.

Projeto criado para o desafio open source da DIO. Sugestões e contribuições são bem-vindas.
