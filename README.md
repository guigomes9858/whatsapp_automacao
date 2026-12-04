# WhatsApp Automação 📲

Envio automático de mensagens personalizadas via **WhatsApp Web** utilizando Python e Selenium.

## Funcionalidades

- Leitura de contatos a partir de um arquivo Excel (`contatos.xlsx`)
- Mensagens personalizadas com substituição do nome (`{nome}`)
- Registro de envios com data e hora em `registro_respostas.xlsx`
- Evita reenviar para contatos que já receberam
- Ideal para campanhas, lembretes e notificações em massa

## Como usar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Prepare seus contatos: copie `contatos.exemplo.csv` para uma planilha chamada `contatos.xlsx`, com as colunas `Nome` e `Telefone` (com DDI e DDD, só números, ex.: `5511987654321`). O arquivo `contatos.xlsx` não vai para o repositório — ele está no `.gitignore`.

3. Edite `mensagem.txt` com a sua mensagem. Use `{nome}` onde quiser o nome do contato.

4. Execute:

```bash
python enviar_mensagens.py
```

5. Escaneie o QR code e aguarde o envio das mensagens.

### Caminhos personalizados (opcional)

Você pode mudar os arquivos usados com variáveis de ambiente:

```bash
CONTATOS_PATH=meus_contatos.xlsx MENSAGEM_PATH=promocao.txt python enviar_mensagens.py
```

## Aviso

Use com moderação e só envie mensagens para contatos que autorizaram o contato. Envios em massa podem levar ao bloqueio do número pelo WhatsApp.

## Autor

Guilherme Gomes — estudante de Análise e Desenvolvimento de Sistemas.
