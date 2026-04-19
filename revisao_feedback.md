# Relatório de Revisão de Código e Documentação (Sprint 1)

## Pontos Positivos
1. **Testabilidade:** O código separou a lógica de negócio (função `converter_moeda`) da interface CLI (bloco `if __name__ == "__main__":`), o que permitiu criar testes unitários isolados e eficientes.
2. **Cobertura:** Os testes contemplam cenários de "Caminho Feliz" (conversões corretas) e "Caminhos de Erro" (moeda inválida e valor negativo).
3. **Documentação:** O README está usando Markdown adequadamente e possui o diagrama de fluxo em formato Mermaid, o que ajuda na renderização nativa pelo GitHub.

## Sugestões de Melhoria (Para a próxima Sprint)
1. **Integração de API Externa:** Mover do dicionário estático `TAXAS` para uma API de cotações em tempo real usando a biblioteca `requests`, implementando cache e respostas de erro caso a API saia do ar.
2. **Interface Gráfica:** Substituir o CLI básico por uma interface web utilizando Flask ou Streamlit para melhorar a experiência do usuário.
3. **Tipagem:** Adicionar Type Hints nativos do Python (ex: `valor: float, origem: str`) na função principal para melhorar a legibilidade e a predição da IDE.