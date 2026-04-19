# agile-docs-and-code
# Agile Docs & Code: Conversor de Moedas

## Descrição da Funcionalidade
O sistema é um conversor de moedas simples via linha de comando (CLI) construído em Python. Ele permite que usuários convertam valores numéricos entre três moedas suportadas (USD, BRL, EUR) respeitando critérios de arredondamento e validações de segurança.

## Diagrama de Fluxo
```mermaid
graph TD;
    A[Início] --> B[Usuário insere Valor, Origem e Destino];
    B --> C{Entradas são válidas?};
    C -- Não --> D[Exibe mensagem de erro ValueError];
    C -- Sim --> E[Converte moeda Origem para base USD];
    E --> F[Converte base USD para moeda Destino];
    F --> G[Arredonda para 2 casas decimais];
    G --> H[Exibe o Resultado];
    D --> I[Fim];
    H --> I;
```

## Interfaces Necessárias
- **Interface de Usuário:** CLI (Command Line Interface) nativa do terminal Python. O usuário interage digitando dados nos inputs padrão.
- **Interface de Código:** Função interna `converter_moeda(valor, origem, destino)` projetada para ser reaproveitada ou consumida por outras interfaces (como Web ou Desktop).

## Banco de Dados ou Detalhes de Armazenamento
Não foi necessário utilizar Banco de Dados relacional ou NoSQL. As taxas cambiais e as moedas permitidas estão armazenadas em memória, em um Dicionário Python (`TAXAS`) que atua como a fonte da verdade estática durante o tempo de execução.

## APIs ou Serviços Externos
Para fins desta Sprint de simulação, optou-se por não depender de APIs web externas (como ExchangeRate-API). O cálculo utiliza uma tabela de conversão local fixa (Mock de API) para garantir previsibilidade nos testes unitários e permitir execução offline.