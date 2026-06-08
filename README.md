# Barberia do Calvo aos 15

Sistema desenvolvido em Python para controlar a fila de atendimento, os serviços realizados e o faturamento de uma barbearia.

O projeto foi feito como desafio prático de programação, usando conceitos básicos como `while`, `for`, `if`, listas, dicionários e fila.

## Objetivo do Sistema

O objetivo é simular o funcionamento de uma barbearia, permitindo:

- cadastrar clientes na fila;
- escolher um ou mais serviços para cada cliente;
- atender os clientes por ordem de chegada;
- calcular o valor total de cada atendimento;
- gerar um relatório de gestão com os dados do dia.

## Arquivo Principal

O sistema está no arquivo:

```text
barberia do calvo aos 15.py
```

## Como Executar

Para rodar o sistema, é necessário ter o Python instalado.

Abra o terminal na pasta do projeto e execute:

```bash
python "barberia do calvo aos 15.py"
```

Como o nome do arquivo possui espaços, é importante usar aspas no comando.

## Serviços Disponíveis

| Código | Serviço | Valor |
|---|---|---:|
| 1 | Corte | R$ 30,00 |
| 2 | Barba | R$ 20,00 |
| 3 | Sobrancelha | R$ 10,00 |
| 4 | Corte + Barba | R$ 45,00 |

## Funcionalidades

O menu principal possui as seguintes opções:

1. Cadastrar cliente;
2. Atender próximo cliente;
3. Mostrar fila;
4. Relatório de gestão;
5. Sair.

## Controle de Fila

O sistema usa `deque`, da biblioteca `collections`, para controlar a fila.

Essa escolha foi feita porque a barbearia funciona com ordem de chegada:

> O primeiro cliente que entra na fila deve ser o primeiro a ser atendido.

No código, o cliente entra na fila com:

```python
fila.append(cliente)
```

E o próximo cliente é chamado com:

```python
cliente = fila.popleft()
```

Isso evita problemas de lentidão quando houver muitos clientes na fila.

## Cadastro de Cliente

Ao cadastrar um cliente, o sistema pede:

- nome do cliente;
- um ou mais serviços desejados.

O cliente pode escolher vários serviços diferentes no mesmo atendimento.  
O sistema também evita que o mesmo serviço seja adicionado repetidamente para o mesmo cliente por engano.

## Relatório de Gestão

O relatório mostra:

- quantidade total de clientes atendidos;
- quantidade de clientes ainda na fila;
- quantidade realizada de cada tipo de serviço;
- valor arrecadado por cada serviço;
- faturamento total;
- histórico dos clientes atendidos.

## Conceitos de Python Utilizados

Neste projeto foram utilizados:

- variáveis;
- entrada de dados com `input`;
- saída de dados com `print`;
- condicionais `if`, `elif` e `else`;
- laço de repetição `while`;
- laço `for`;
- listas;
- dicionários;
- conjuntos (`set`);
- fila com `deque`;
- contadores;
- acumuladores.

## Observação Sobre Muitos Clientes

O sistema foi feito pensando na lógica correta de fila.  
Por isso foi usado `deque`, que é mais adequado para remover o primeiro item da fila do que uma lista comum usando `pop(0)`.

Para uma atividade prática, ele suporta muitos clientes sem problema.  
O limite real dependeria apenas da memória do computador, caso fossem cadastrados milhares ou milhões de registros.

## Autor

Fernando Araujo

Projeto desenvolvido para atividade prática de Programação em Python.
