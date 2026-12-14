from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import Select
from pathlib import Path

import time

url='https://qa-consolidacion.snic.secihti.mx/'
correo="cesar5095@hotmail.com"
contra="temporal1QA@"
curp="GUNP080906HDFZRDA2" #'GAMR090126MDFRJNA6'

driver=webdriver.Chrome()

driver.maximize_window()

wait=WebDriverWait(driver,5)
espera=WebDriverWait(driver,60)
path=str(Path(__file__).resolve().parent.parent/'selenium'/"Original.pdf")

def iniciar(driver):
    driver.get(url)

def clic(XPath):
    try:
        boton=wait.until(ec.element_to_be_clickable((By.XPATH, XPath)))
        boton.click()
    except Exception as e: 
        print(f'Error en este botón {e}')

def input(XPath, YPath):
    insert=wait.until(ec.presence_of_element_located((By.XPATH,XPath)))
    insert.send_keys(YPath)
    

def esperar(XPath):
    espera.until(ec.presence_of_element_located((By.XPATH, XPath)))

def select(XPath, YPath):
    seleccionar=wait.until(ec.presence_of_element_located((By.XPATH, XPath)))
    presionar=Select(seleccionar)
    presionar.select_by_visible_text(YPath)


try:
    iniciar(driver)#Abre el navegador y maximiza la ventana
    clic('//*[@id="page-content-wrapper"]/div[1]/div/div[2]/button')# da clic a iniciar sesión
    input('//*[@id="username"]', correo)#Mete el correo
    input('//*[@id="password"]', contra)#Mete la contraseña
    clic('//*[@id="kc-form-login"]/button')#Le da clic en iniciar sesión al ya tener puesto el correo y contraseña
    esperar('//*[@id="page-content-wrapper"]/div[1]/div/div[2]/div[1]/div/div/div/button')#Espera para que se pueda poner el codigo de verificación
    clic('//*[@id="page-content-wrapper"]/div[1]/div/div[2]/div[1]/div/div/div/button')#Le da clic al boton de crear nueva solicitud-Ver mis solicitudes
    esperar('//*[@id="page-content-wrapper"]/div[1]/div/div[3]/div/div/div/div/div/div/div[2]/div[2]/div[2]/button')#Espera a que carguen todas las solicitudes canceladas y en espera
    clic('//*[@id="page-content-wrapper"]/div[1]/div/div[5]/div[1]/div/div[3]/button')#Le da clic al botón de participar en la convocatoria de de maternidad y paternidad
    clic('//*[@id="modal-confirmacion-modalidades___BV_modal_body_"]/div[2]/button[2]')#Le da clic a confirmar convocatoria
    #clic('//div[div[1]/span[contains(text(), "EN PROCESO")]]/div[2]/div[2]/button')#clic a la convocatoria en proceso
    clic('//*[@id="page-content-wrapper"]/div[1]/div/div[3]/div[2]/div/div/div/div[7]/button')#le da clic en confirmar datos
    clic('//*[@id="modal-confirmar-datos-beca___BV_modal_footer_"]/button[2]')#Confirma los datos ventana emergente
    time.sleep(8)
    clic('//*[@id="page-content-wrapper"]/div[1]/div/div[3]/div[2]/div/div/div/form/div[3]/button')#Clic para confirmar los datos de contacto
    clic('//*[@id="modal-confirmar-datos-contacto___BV_modal_footer_"]/button[2]')#confirma los datos en la ventana emergente
    clic('//*[@id="page-content-wrapper"]/div[1]/div/div[3]/div[2]/div/div/div/div[3]/div[2]/button')#Le da clic al boton de agregar hijo
    clic('//label[contains(text(),"Adopción")]')#Le da clic en adopción
    input('//input[@placeholder="Ingresa la CURP"]', curp)#Ingresa el CURP
    clic('//*[@id="modal-agregar-hijo___BV_modal_body_"]/div/div[2]/form/div[2]/div[2]/button[1]')#Clic en boton buscar
    esperar('//*[@id="modal-agregar-hijo___BV_modal_body_"]/div/div[2]/form/div[6]/button[1]')#Espera a que cargue la siguiente ventana
    input('//fieldset[legend[contains(text(),"Fecha de adopción según el documento que lo acredite")]]/div/div//input','20-08-2026')# coloca la fecha de
    clic('//*[@id="modal-agregar-hijo___BV_modal_body_"]/div/div[2]/form/div[6]/button[1]')#clic al boton de guardar
    time.sleep(3)
    clic('/html/body/div/div/div/div[1]/div/div[3]/div[2]/div/div/div/div[4]/table/tbody/tr/td[5]/div/button[1]')#clic al boton para subir documentos
    input('//input[@type="file"]', path)#Agrega el documento
    time.sleep(7)
    clic('//button[contains(text(),"Cerrar")]')#DEspues del documento le da clic al boton de subir
    clic('//label[contains(text(), "Confirmo que toda información proporcionada es verídica")]')#Clic al primer checkbox
    clic('//label[contains(text(), "Acepto los términos y condiciones")]')#Clic al segundo checkbox
    clic('//label[contains(text(), "Acepto que mis datos personales")]')#Clic al tercer checkbox
    clic('//*[@id="page-content-wrapper"]/div[1]/div/div[3]/div[2]/div/div/div/div[2]/div[5]/button[2]')#Clic a enviar y firmar solicitud
    input('//*[@id="input-password-envio"]', contra)#Ingresa la contraseña
    clic('//*[@id="modal-confirmar-envio-solicitud___BV_modal_footer_"]/button[1]')#Clic en cancelar para que se regrese
    clic('//*[@id="page-content-wrapper"]/div[1]/div/div[3]/div[1]/div/div/div/button')#Clic en cancelar solicitud
    input('//*[@id="input-motivo-cancelacion-patmat"]', "AAAAAAAAAAAAAAAAAAAAAAAAA")#Ingresa 20 caracteres para cancelar la solicitud
    clic('//button[contains(text(),"Siguiente")]')#Clic en siguiene para firmar la cancelación
    input('//*[@id="input-password-cancelacion-patmat"]', contra)#Confirma la cancelación poniendo la contraseña
    clic('//button[contains(text(),"Sí, enviar")]')#Clic en enviar la cancelación de la solicitud



except Exception as e:
    print("ERROR EN EL BOTÓN")
    print("Tipo de error:", type(e).__name__)
    print("Mensaje:", str(e))
    print("Detalle:", repr(e))

finally:
    if driver:
        time.sleep(5)
        driver.quit()

