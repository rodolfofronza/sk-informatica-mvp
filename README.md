# SK Informática — MVP de Gestão de Ordens de Serviço e Estoque

Protótipo funcional desenvolvido em **Python (Flask)** com banco de dados relacional **SQLite** (`sk_informatica.db`) para controle operacional de assistência técnica.

## Funcionalidades Principais
- **Autenticação (`templates/login.html`):** controle de acesso para técnicos da bancada.
- **Quadro Kanban (`templates/kanban.html`):** acompanhamento visual das Ordens de Serviço (`#23004`, `#23005`, `#23006`) e atualização de status.
- **Controle de Estoque (`templates/estoque.html`):** consulta de peças e baixa automática de unidades com atualização imediata de saldo.

## Como Executar Localmente

1. Certifique-se de ter o **Python 3** instalado no ambiente.
2. Instale a dependência principal pelo terminal na pasta do projeto:
   ```bash
   pip install flask

3. Inicie o servidor local:
   ```bash
   python app.py

```markdown
## Roteiro de Testes e Validação

- **Credenciais de acesso:**
  - **E-mail:** `tecnico@skinfo.local`
  - **Senha:** `123456`
- **Cenários validados:**
  1. Login com credenciais válidas e redirecionamento para o painel Kanban.
  2. Movimentação da O.S. `#23005` para a coluna **Concluído**.
  3. Baixa de `1` unidade do item **SSD Kingston 1TB** no estoque (atualização de saldo de `50` para `49`).

## Auto-Revisão Técnica (Code Review)

Análise crítica realizada sobre a estrutura atual do MVP antes da consolidação na branch principal:

- **Arquitetura:** a aplicação centraliza rotas, regras de negócio e acesso ao banco SQLite no arquivo `app.py`, o que agiliza a validação inicial do protótipo, mas exigirá a separação em módulos (Blueprints, camada de serviços e repositórios) nas próximas versões.
- **Segurança:** para o ambiente de testes foram utilizadas credenciais fixas e senhas em texto simples; em produção será indispensável aplicar *hashing* de senhas (`werkzeug.security`), proteção CSRF nos formulários e variáveis de ambiente para a `secret_key` da sessão.
- **Refatoração e Legibilidade:** as consultas SQL e validações de saldo de estoque podem ser extraídas para funções auxiliares reutilizáveis, reduzindo duplicação de código e facilitando a criação de testes automatizados.
