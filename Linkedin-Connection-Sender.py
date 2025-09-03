# Importing necessary libraries
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.common.keys import Keys

# Message to be sent
message = {
    "Olá {nome}, vi seu perfil e acredito que temos interesses profissionais em comum. Gostaria de me conectar para trocar experiências.",
    "Prezado(a) {nome}, admiro sua trajetória na área da tecnologia e gostaria de adicionar você à minha rede.",
    "Olá {nome}, acompanho seus conteúdos e percebo muito valor em sua atuação. Será um prazer me conectar com você.",
    "Boa tarde, . Estou expandindo minha rede de contatos na área de tecnologia e acredito que sua experiência pode agregar muito.",
    "Olá {nome}, acredito que conexões geram boas oportunidades de colaboração. Gostaria de incluir você na minha rede."
}

# Setting up the WebDriver
driver = webdriver.Chrome()
driver.get("https://www.linkedin.com/login")
driver.maximize_window()
sleep(2)

# Logging into LinkedIn
username = driver.find_element(By.ID, "username")