from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
import pandas as pd

browser = webdriver.Chrome()
browser.get('https://advancerh.com.br/vagas.php')
sleep(5)  # ajuste o tempo conforme o carregamento

# Pega todos os contêineres das vagas
vagas_containers = browser.find_elements(By.CSS_SELECTOR, "div.card-body")

with open('vagas_emails.csv', 'w', encoding='utf-8') as f:
    f.write("Vaga,Emails\n")
    for vaga_div in vagas_containers:
        try:
            # Pega o título da vaga (texto dentro do <strong> em <h5>)
            titulo = vaga_div.find_element(By.CSS_SELECTOR, "h5 > strong").text.strip()
        except:
            titulo = "SEM TÍTULO"
        
        # Pega todos os links mailto dentro do container
        emails_links = vaga_div.find_elements(By.XPATH, ".//a[starts-with(@href, 'mailto:')]")
        emails = [e.get_attribute('href').replace('mailto:', '').strip() for e in emails_links]

        emails_str = "; ".join(emails) if emails else "SEM EMAIL"
        
        # Salva no CSV
        f.write(f'"{titulo}","{emails_str}"\n')
        print(f"Vaga: {titulo} | Emails: {emails_str}")

browser.quit()

