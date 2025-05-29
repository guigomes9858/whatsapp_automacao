
# WhatsApp Automação 📲

Este projeto realiza o envio automático de mensagens personalizadas via **WhatsApp Web** utilizando Python e Selenium.

## Funcionalidades
- Leitura de contatos a partir de um arquivo Excel (`contatos.xlsx`)
- Mensagens personalizadas com substituição do nome
- Registro de envios com data e hora em `registro_respostas.xlsx`
- Evita reenviar para contatos que já receberam
- Ideal para campanhas, lembretes e notificações em massa

## Como usar

1. Instale as dependências:
```bash
pip install pandas selenium openpyxl
```

2. Abra o WhatsApp Web no navegador com o ChromeDriver instalado.

3. Execute:
```bash
python enviar_mensagens.py
```

4. Escaneie o QR code e aguarde o envio das mensagens.

## Desenvolvido por

**Guilherme Gomes**  
📧 ggomes1934@gmail.com

---
