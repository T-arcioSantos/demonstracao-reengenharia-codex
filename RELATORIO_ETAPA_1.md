# Relatorio da Etapa 1

## 1. Finalidade do fragmento criado

O fragmento criado representa um servico simplificado de controle de estoque de produtos. Ele foi desenvolvido em Python 3 como base para uma demonstracao posterior de traducao automatizada para outra linguagem de programacao, no contexto de um relatorio academico sobre reengenharia de software.

## 2. Estrutura dos arquivos

- `produto.py`: define a classe `Produto`, responsavel por armazenar codigo, nome, preco e quantidade em estoque.
- `estoque_service.py`: define a classe `EstoqueService`, responsavel pelas operacoes e regras de negocio do estoque.
- `test_estoque_service.py`: contem testes automatizados com `unittest`.
- `README.md`: apresenta instrucoes breves para executar os testes.
- `RELATORIO_ETAPA_1.md`: registra a finalidade, a estrutura, as regras e o resultado da etapa.

## 3. Regras de negocio implementadas

- Cadastro de novos produtos em memoria.
- Bloqueio de cadastro com codigo duplicado.
- Validacao para impedir nome de produto vazio.
- Rejeicao de precos menores ou iguais a zero.
- Rejeicao de quantidade inicial negativa.
- Registro de entrada de unidades no estoque.
- Registro de saida de unidades do estoque.
- Bloqueio de saida maior que a quantidade disponivel.
- Listagem de produtos com quantidade abaixo de um limite informado.

## 4. Resultado da execucao dos testes

Comando utilizado:

```bash
python -m unittest -v
```

Resultado: todos os testes automatizados foram executados com sucesso.

## 5. Resumo academico

O fragmento implementa um servico de controle de estoque pequeno, modular e legivel, utilizando apenas recursos da biblioteca padrao do Python. A separacao entre entidade (`Produto`) e servico (`EstoqueService`) facilita a compreensao das responsabilidades do sistema e fornece uma base adequada para estudos de reengenharia, especialmente em cenarios de traducao automatizada entre linguagens de programacao.
