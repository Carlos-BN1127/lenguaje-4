from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://www.saucedemo.com/")
driver.find_element("id","user-name").send_keys("standard_user")
driver.find_element("id","password").send_keys("secret_sauce")
driver.find_element("id","login-button").click()

time.sleep(3)

soup = BeautifulSoup(driver.page_source,"html.parser")

nombres = [i.text for i in soup.select(".inventory_item_name")]
precios = [i.text for i in soup.select(".inventory_item_price")]

df = pd.DataFrame(list(zip(nombres, precios)), columns=["Producto","Precio"])

print(df)

driver.quit()