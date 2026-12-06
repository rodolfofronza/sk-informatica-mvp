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
