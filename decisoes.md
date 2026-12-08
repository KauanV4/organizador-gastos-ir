Decisões de projeto

- **Camadas separadas**: o `gasto.py` valida os dados, o `registro.py` guarda e calcula, o `repositorio.py` só salva e lê arquivos, e o `main.py` só conversa com o usuário.
- **Limites como constantes** no topo do `registro.py`, fáceis de atualizar. A ideia é movê-los para um `config.py`.
- **Comprovante**: gasto dedutível sem comprovante fica fora do cálculo e aparece numa lista de alerta.
- **`float` na v1**: para dinheiro o ideal é `Decimal`, sera implementado na proxima versão do projeto
- **Escopo**: só as deduções. O imposto devido envolve a tabela progressiva e regras que mudaram em 2026, o que está fora do objetivo do estudo.
- **Conflito de texto**: métodos da classe com o uso de métodos de strings (.title e .lower em casos diferentes) geravam conflitos entre si na criação de dependentes e gastos, foi usado .lower() em todos os métodos de classe que tem contato com o menu como solução.
- **Método de criação de testes alterados**: exemplos.py era um placeholder com testes gerados com IA para encontrar problemas durante o desenvolvimento, um documento com pytest foi implementado devido sua eficiência superior e com o intuito adicional para praticar com este framework.
- **Beneficiario ausente nos dados de resumo json**: problema derivado do metodo de strings em conflito anterior, solução: implementar a variavel e colocar no print.
