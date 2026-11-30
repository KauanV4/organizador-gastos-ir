Decisões de projeto

- **Camadas separadas**: o `gasto.py` valida os dados, o `registro.py` guarda e calcula, o `repositorio.py` só salva e lê arquivos, e o `main.py` só conversa com o usuário.
- **Limites como constantes** no topo do `registro.py`, fáceis de atualizar. A ideia é movê-los para um `config.py`.
- **Comprovante**: gasto dedutível sem comprovante fica fora do cálculo e aparece numa lista de alerta.
- **`float` na v1**: para dinheiro o ideal é `Decimal`, sera implementado na proxima versão do projeto
- **Escopo**: só as deduções. O imposto devido envolve a tabela progressiva e regras que mudaram em 2026, o que está fora do objetivo do estudo.
