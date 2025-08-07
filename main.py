from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas

#Guardará todos los libros con sus datos
diccionario_libros = {}

#Obtiene driver de GoodReads
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://www.goodreads.com/")

#Accede a página de Awards
awards_image = driver.find_element(By.ID, value="choiceLogo")
driver.execute_script("arguments[0].scrollIntoView();", awards_image)
awards_image.click()

#Cierra pop-up de login
time.sleep(1)
close_button = driver.find_elements(By.CSS_SELECTOR, value='button.gr-iconButton')[3]
close_button.click()

#Accede a resultados de Awards
view_results = driver.find_element(By.CSS_SELECTOR, value='a.gcaButton')
view_results.click()
time.sleep(3)

#Obtiene el número de categorías
categorias = driver.find_elements(By.CSS_SELECTOR, value="li.categoriesList__category")

# Repite el procedimiento para cada categoría. 
for i in range(0, len(categorias)-1):
    #Obtiene el contenido del navegador (porque es dinámico)
    contents = driver.page_source 
    soup = BeautifulSoup(contents, "html.parser")

    # Obtiene la categoría, título del libro y autor.
    categoria = soup.find(name="div", class_="gcaMastheader")
    titulo = soup.find(name="a", class_="winningTitle")
    autor = soup.find(name="span", itemprop="name")

    #Guarda datos en diccionario
    dict_actual = {
        "Categoria": categoria.getText().replace("Readers' Favorite ", ""),
        "Titulo": titulo.getText(),
        "Autor": autor.getText()
    }

    #Añade diccionario al general
    diccionario_libros[i] = dict_actual

    #Se direcciona a la siguiente categoría
    time.sleep(2)
    next_cat = driver.find_elements(By.CSS_SELECTOR, value='a.gcaPollLink--next')[0]
    next_cat.click()

# Al terminar, crea CSV con datos del diccionario general.
new_data = pandas.DataFrame.from_dict(diccionario_libros, orient="index") #Los keys del diccionario se hacen el índice (filas)
new_data.to_csv("GoodReads-Awards.csv", index=False)


