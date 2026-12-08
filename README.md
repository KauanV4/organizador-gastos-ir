# organizador-gastos-ir
Um projeto de estudo em Python (POO) que registra gastos e organiza os que podem ser deduzidos do Imposto de Renda brasileiro, comparando o modelo completo e o simplificado. As regras são fixas para o ano-calendário 2025 e não são atualizadas.


Avisos:

- As regras são do **ano-calendário 2025** (declaração de 2026) e **não são atualizadas**.
  Para outro ano, é preciso editar os limites no código.
- O programa **não calcula o imposto devido** (tabela progressiva), só as deduções.
- Não substitui o programa da Receita Federal nem a orientação de um contador.
 
-O que faz

- Cadastra dependentes
- Registra gastos com categoria, forma de pagamento, data, beneficiário (titular ou dependente), documento do prestador e comprovante
- Valida os dados (valor, categoria, forma de pagamento, data e documento obrigatório em saúde e educação)
- Lista os gastos de um ano
- Calcula as deduções do ano e indica qual modelo compensa mais

-Como rodar

Desenvolvido com Python 3.13. Não precisa instalar nenhuma biblioteca.

```bash
git clone https://github.com/SEU-USUARIO/organizador-gastos-ir.git
cd organizador-gastos-ir

python main.py      # menu interativo
python docs/tests   # demonstração com dados de teste

```
-Roadmap do projeto:

- [x] Classe `Gasto` com validações
- [x] `RegistroGastos`: totais por categoria e cálculo das deduções
- [x] Menu interativo
- [x] Salvar e carregar em JSON
- [x] Testes automatizados com `pytest`
- [ ] v2: trocar o JSON por SQLite | -Em andamento-
- [ ] Melhorias: `pathlib`, type hints, exceções próprias, `date` e `Decimal`
- [ ] Consulta de CNPJ do prestador via API
- [ ] API (FastAPI) e interface web


Autor:
Kauan V. Castro

