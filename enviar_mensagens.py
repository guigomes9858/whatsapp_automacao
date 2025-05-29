
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urllib.parse import quote
from datetime import datetime
import time
import os

contatos_path = "contatos.xlsx"
mensagem_path = "mensagem.txt"
registro_path = "registro_respostas.xlsx"

contatos = pd.read_excel(contatos_path)
with open(mensagem_path, 'r', encoding='utf-8') as f:
    mensagem = f.read()

if os.path.exists(registro_path):
    registro_df = pd.read_excel(registro_path)
else:
    registro_df = pd.DataFrame(columns=["Nome", "Telefone", "Data de Envio", "Resposta"])

telefones_enviados = set(registro_df["Telefone"].astype(str))

driver = webdriver.Chrome()
driver.get("https://web.whatsapp.com")
WebDriverWait(driver, 120).until(
    EC.presence_of_element_located((By.XPATH, "//div[@contenteditable='true']"))
)

for index, row in contatos.iterrows():
    nome = row["Nome"]
    telefone = str(row["Telefone"])

    if telefone in telefones_enviados:
        print(f"🔁 Mensagem já enviada anteriormente para {nome} ({telefone}), pulando...")
        continue

    mensagem_pessoa = mensagem.replace("{nome}", nome)
    mensagem_codificada = quote(mensagem_pessoa)
    url = f"https://web.whatsapp.com/send?phone={telefone}&text={mensagem_codificada}"

    driver.get(url)
    try:
        WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.XPATH, "//div[@contenteditable='true']"))
        )
        mensagem_box = driver.find_element(By.XPATH, "//div[@contenteditable='true']")
        mensagem_box.send_keys(Keys.ENTER)
        print(f"✅ Mensagem enviada para {nome}")

        registro_df.loc[len(registro_df)] = {
            "Nome": nome,
            "Telefone": telefone,
            "Data de Envio": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Resposta": ""
        }

    except Exception as e:
        print(f"❌ Erro ao enviar para {nome}: {e}")

    time.sleep(5)

# driver.quit()  # deixe comentado se estiver testando
registro_df.to_excel(registro_path, index=False)
