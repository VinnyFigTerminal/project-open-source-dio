# Como contribuir com o Trilha

Para comunicar um erro, [abra uma issue](https://github.com/VinnyFigTerminal/project-open-source-dio/issues/new) com a versão do Python, um exemplo fictício de aulas, o comando usado e os resultados esperado e observado.

## Primeiro pull request

1. Faça um fork e clone sua cópia.
2. Crie uma branch com `git switch -c melhoria/resumo-semanal` ou outro nome relacionado à mudança.
3. Rode `python -m unittest -v` antes de editar.
4. Implemente uma alteração pequena. Inclua um teste que demonstre o comportamento e atualize o README se mudar a interface.
5. Rode a suíte novamente e confira a saída com `python trilha.py aulas.txt --dias-uteis`.
6. Faça o commit, envie a branch ao seu fork e abra um pull request para a branch main deste projeto. Explique o problema, a solução e como testou.

## Ideias para começar

- Adicionar um teste de mudança de ano entre duas sessões.
- Permitir que o usuário indique datas de folga.
- Exibir a quantidade de minutos planejada por semana.

Preserve a ordem das aulas, o total de minutos e os arquivos existentes. Mantenha os exemplos livres de dados pessoais e trate os demais participantes com respeito.
