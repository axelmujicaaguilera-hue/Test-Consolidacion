from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time 

# datos
URL = "https://dv-rizoma.snic.secihti.mx/" #cambiar a rizoma
CONTRASENA  = "temporal1DEV@"
USUARIO = "cesar5095@hotmail.com"
#USUARIO = "yehoshuahaxelmujica@gmail.com"
#CURP = "GAMR090126MDFRJNA6"
#FECHA = "24/11/2026"
driver = webdriver.Chrome() # se establece en que navegador se va a abrir 
wait = WebDriverWait(driver, 10)

#FUNCIONES

#autentificar con correo electronico 
def autentificacion (correo):
    primer_pagina = driver.current_window_handle #toma el id de la pagina actual
    clic ('//*[@id="kc-mfa-method-form"]/div[1]/button[1]/span[1]', 'seleccionar metodo de autenticacion')
    driver.switch_to.new_window ('tab') #nueva pestaña tab=pestaña window =vwentamna
    driver.get('https://dv-fake-mail.snic.secihti.mx/') #indicamos que direccion tiene la pagina
    clic(f'//div[@title="{correo}"]', 'clic en el correo electronico')
    codigo = texto('//*[@id="content-tabpanel-html"]/div/div/p[3]')  #copia texto del correo electronico
    #cambiar de pestaña/cerrar pestaña
    driver.switch_to.window(primer_pagina)
    escribir (codigo,'//*[@id="emailCode"]')
    clic ('//*[@id="kc-login"]', 'clic en el boton de aceptar codigo de autenticacion')

#ENTRAR EN LA LOCACION DE XPATH COLOCADO 
def clic (location,nombre):
    try:
        elemento = wait.until(EC.element_to_be_clickable((By.XPATH,location)))
        elemento.click()
    except Exception as e:
        raise Exception(f'fallo en el paso {nombre}_{e}')

#ESCRIBIR EL DATO ESCOGIDO DENTRO DE LA UBICACION COLOCADA (XPATH)  
def escribir (dato,ubi):
    #try:
    escribir=wait.until(EC.visibility_of_element_located((By.XPATH,ubi))) 
    escribir.send_keys(dato)
    ''' except Exception as i:
            raise Exception(f'fallo en el paso {ubi}_{i}')''' 

#EXTRAER TEXTO
def texto (location)->str:
    return wait.until(EC.visibility_of_element_located((By.XPATH,location))).text.strip()

#SELECCIONAR DATOS DE UNA LISTA
def seleccionar_lista (dato,ubi):
    try:
        seleccionar=wait.until(EC.visibility_of_element_located((By.XPATH,ubi))) 
        seleccionar = Select(seleccionar)
        seleccionar.select_by_visible_text(dato)
        #seleccionar.select_by_index(dato)  #numero, todos los datos tienen un id unico, ese es el index. aunque no nos salga en el codigo siempre tiene uno
        #seleccionar.select_by_value(dato) #dice directamente que tipo de dato es . se pone como value = [tipo de value], pero si todos son iguales no se puede usar
    except Exception as i:
        raise Exception(f'fallo en el paso {ubi}_{i}')

try:
    driver.maximize_window() #maximisa la pagina web que nos va a aparecer para tenerla en vista completa
    driver.get(URL) #abre el url que le damos en el navegador que le establecimos con anterioridad
    clic ('//*[@id="page-content-wrapper"]/div[1]/div/div/div[1]/button','iniciar sesion') #iniciar sesion 
    #ingresa credenciales
    escribir (USUARIO, '//*[@id="username"]') 
    escribir (CONTRASENA, '//*[@id="password"]')
    clic ('//*[@id="kc-login"] | //*[@id="kc-form-login"]/button','aceptar credenciales') # acepta credenciales

    autentificacion (USUARIO)
    time.sleep(5)
    driver.get("https://dv-rizoma.snic.secihti.mx/educacion/idiomas") #ENTRA DIRECTAMENTE EN EL APARTADO QUE SE QUIERE PROBAR
    clic ('//*[@id="page-content-wrapper"]/div[1]/div/div/div[3]/header[1]/div[2]/button/span[2]', 'clic en agregar nuevo idioma')
    seleccionar_lista ('French', '//*[@id="idiomas.idiomas-nombre-id"]') #Seleccionar el idioma de la lista
    seleccionar_lista ('Avanzado','//*[@id="idiomas.idiomas-dominio-id"]') #Seleccionar el dominio de la lista'
    seleccionar_lista ('Intermedio','//*[@id="idiomas.idiomas-conversacion-id"]') #Seleccionar el nivel de conversacion de la lista
    seleccionar_lista ('Intermedio','//*[@id="idiomas.idiomas-lectura-id"]') #Seleccionar el nivel de lectura de la lista
    seleccionar_lista ('Básico','//*[@id="idiomas.idiomas-escritura-id"]') #Seleccionar el nivel de escritura de la lista
    #clic ('//span[contains(text(),"Si")]', 'clic en el boton de certificado')  #RADIO BOTTON SI O NO, SE PUEDE UBICAR CON EL TEXTO QUE TIENE EL LABEL
    clic ('//*[@id="page-content-wrapper"]/div[1]/div/div/div[3]/div[10]/button[2]', 'clic en guardar idioma') 

    time.sleep(20)
except Exception:
    raise Exception (f"Error {Exception}" )

