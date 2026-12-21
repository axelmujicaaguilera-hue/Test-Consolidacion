from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time 

# datos
URL = "https://dv-consolidacion.snic.secihti.mx/"
CONTRASENA  = "temporal1DEV@"
USUARIO = "cesar5095@hotmail.com"
#USUARIO = "yehoshuahaxelmujica@gmail.com"
CURP = "GAMR090126MDFRJNA6"
FECHA = "24/11/2026"
driver = webdriver.Chrome() # se establece en que navegador se va a abrir 
wait = WebDriverWait(driver, 10)

#FUNCIONES

#autentificar con correo electronico 
def autentificacion (correo):
    primer_pagina = driver.current_window_handle #toma el id de la pagina actual
    clic ('//*[@id="kc-mfa-method-form"]/div[1]/button[1]/span[1]')
    driver.switch_to.new_window ('tab') #nueva pestaña tab=pestaña window =vwentamna
    driver.get('https://dv-fake-mail.snic.secihti.mx/') #indicamos que direccion tiene la pagina
    clic(f'//div[@title="{correo}"]')
    codigo = texto('//*[@id="content-tabpanel-html"]/div/div/p[3]')
    #cambiar de pestaña/cerrar pestaña
    driver.switch_to.window(primer_pagina)
    escribir (codigo,'//*[@id="emailCode"]')
    clic ('//*[@id="kc-login"]')

#ENTRAR EN LA LOCACION DE XPATH COLOCADO 
def clic (location):
    #try:
    elemento = wait.until(EC.element_to_be_clickable((By.XPATH,location)))
    elemento.click()
    '''except Exception as e:
        raise Exception(f'fallo en el paso {location}_{e}')'''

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

try:
    driver.maximize_window() #maximisa la pagina web que nos va a aparecer para tenerla en vista completa
    driver.get(URL) #abre el url que le damos en el navegador que le establecimos con anterioridad
    clic ('//*[@id="page-content-wrapper"]/div[1]/div/div[2]/button') #iniciar sesion 
    #ingresa credenciales
    escribir (USUARIO, '//*[@id="username"]') 
    escribir (CONTRASENA, '//*[@id="password"]')
    clic ('//*[@id="kc-login"] | //*[@id="kc-form-login"]/button') # acepta credenciales

    autentificacion (USUARIO)

#seleccionar la solicitud
    clic ('//*[@id="page-content-wrapper"]/div[1]/div/div[2]/div[1]/div/div/div/button')#crear nueva solicitud
    clic ('//*[@id="page-content-wrapper"]/div[1]/div/div[3]/div/div/div/div/div/div/div[2]/div[2]/div[2]/button | //*[@id="page-content-wrapper"]/div[1]/div/div[5]/div/div/div[3]/button') #participar
    
    clic ('//*[@id="page-content-wrapper"]/div[1]/div/div[5]/div[1]/div/div[3]/button | //*[@id="modal-confirmacion-modalidades___BV_modal_body_"]/div[2]/button[2]') #confirmar participacion
    clic ('//*[@id="modal-confirmacion-modalidades___BV_modal_body_"]/div[2]/button[2]')
    clic ('//*[@id="page-content-wrapper"]/div[1]/div/div[3]/div[2]/div/div/div/div[7]/button')
    clic ('//*[@id="modal-confirmar-datos-beca___BV_modal_footer_"]/button[2]')
    clic ('//*[@id="page-content-wrapper"]/div[1]/div/div[3]/div[2]/div/div/div/form/div[3]/button')
    clic ('//*[@id="modal-confirmar-datos-contacto___BV_modal_footer_"]/button[2]')
    clic ('//*[@id="page-content-wrapper"]/div[1]/div/div[3]/div[2]/div/div/div/div[3]/div[2]/button')
#dentro de la solicitud 
    #seleccionar un radio boton - pero lo ubicamos con el texto a traves de label
    clic ('//label[contains(text(),"Adopción")]') 
    #ingresa el curp en la barra de texto indicada 
    escribir (CURP, '//input[@placeholder="Ingresa la CURP"]')
    #boton de buscar 
    clic ('//*[@id="modal-agregar-hijo___BV_modal_body_"]/div/div[2]/form/div[2]/div[2]/button[1]')
    #seleccionar y escribir la fecha en su lugar 
    clic ('//input[@class = "input-pill pr-5 form-control"]')
    escribir (FECHA, '//input[@class = "input-pill pr-5 form-control"]')
    #boton de guardar la informacion 
    clic ('//*[@id="modal-agregar-hijo___BV_modal_body_"]/div/div[2]/form/div[6]/button[1]')
    clic ('//button[@class="btn btn-accion-hijo mr-1 btn-outline-primary btn-sm"]')
#subir un documento 
    time.sleep(2)
    clic ('//input[@type="file"]')
    escribir (r'C:/Users/servicio.social5/Documents/programas/documento1.pdf','//input[@type="file"]')
    time.sleep(22)
except Exception:
    raise Exception (f"Error {Exception}" )

