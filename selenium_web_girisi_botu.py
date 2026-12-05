from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import csv

driver = webdriver.Chrome()
driver.maximize_window()

try:
    # 1. Siteye git ve "Sign in" bağlantısına tıkla
    driver.get("https://github.com")
    wait = WebDriverWait(driver, 10)

    driver.find_element(By.LINK_TEXT, "Sign in").click()

    # 2. E-posta ve şifreyi yaz, Enter ile gönder
    emailInput = wait.until(EC.presence_of_element_located((By.ID, "login_field")))
    emailInput.send_keys("ornek_kullanici@gmail.com")

    passwordInput = driver.find_element(By.ID, "password")
    passwordInput.send_keys("SIFRE_BURAYA_YAZILACAK")
    passwordInput.send_keys(Keys.ENTER)

    # 3. Giriş olduysa ana sayfaya yönlendirilir, olmadıysa süre dolar ve dosyaya giriş başarılı olup olmadığını kaydeder
    try:
        wait.until(EC.url_to_be("https://github.com/"))
        durum = "Giriş başarılı"
    except TimeoutException:
        durum = "Giriş başarısız"

    with open("sonuc.csv", "w", newline="", encoding="utf-8") as dosya:
        yazici = csv.writer(dosya)
        yazici.writerow(["Durum", "Güncel Url"])
        yazici.writerow([durum, driver.current_url])

    print("İşlem tamamlandı:", durum)

finally:
    driver.quit()