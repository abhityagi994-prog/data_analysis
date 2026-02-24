from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#webdriver → Controls the browser.
#By → Defines how you locate elements (ID, NAME, XPATH, CSS, etc.).
#Keys → Special keyboard keys (Enter, Tab, Escape, etc.).
#WebDriverWait → Smart waiting mechanism.
#expected_conditions (EC) → Conditions used with wait (like “element clickable”).

driver = webdriver.Chrome()   #This launches a Chrome browser instance and attaches Selenium to it.
wait = WebDriverWait(driver, 10)   #It means Wait up to 10 seconds for a condition before failing.

driver.get("https://duckduckgo.com/")   #It tells the browser to Navigate to this URL.
box = wait.until(EC.element_to_be_clickable((By.NAME, "q")))

#wait.until(...) → Wait until something becomes true.
#EC.element_to_be_clickable(...) → Condition: element must exist AND be clickable.
#(By.NAME, "q") → Find element whose name="q".

box.send_keys("MyAnime", Keys.ENTER)
first_result = wait.until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="r1-0"]/div[3]/h2/a/span'))
)
first_result.click()


second_result = wait.until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="accept-btn"]'))
)
second_result.click()

wait.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="content"]/div[2]/article[1]/div/div/div/a/b'))).click()

html=driver.page_source

with open('myanimelist.html','w',encoding='utf-8') as f:
    f.write(html)

input("Press Enter to quit...")
driver.quit()