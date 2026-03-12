import time
import sys
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils import excel_exporter


service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# url="https://www.instagram.com/"

# driver.get(url) 
driver.get("https://www.instagram.com/accounts/login/")


time.sleep (5)

"""
On the first project of me which we entered Twitter without using password,we use XPaths of
elements but in Instagram,when we refresh our website,id number of login url changes so we need
to use something different to use that link through Python Selenium. Either we can choose class name
or name selectors to use that.
"""

print("Silakan login MANUAL di browser Instagram...")
input("Jika sudah login (dan homepage IG muncul), tekan ENTER di terminal...")
post_url = sys.argv[1]
load_count = int(sys.argv[2])

print("Membuka postingan:", post_url)
driver.get(post_url)
time.sleep(5)

scroll_count = int(sys.argv[2])

seen = set()
user_names = []
user_comments = []

for i in range(scroll_count):

    comment_blocks = driver.find_elements(
        By.XPATH,
        "//div[.//span[contains(@class,'_ap3a')] and .//span[@dir='auto']]"
    )

    for block in comment_blocks:
        try:
            username = block.find_element(
                By.XPATH,
                ".//span[contains(@class,'_ap3a')]"
            ).text.strip()

            comment = block.find_element(
                By.XPATH,
                "./div[last()]//span[@dir='auto']"
            ).text.strip()

            if not comment or comment == username or len(comment) < 10:
                continue

            key = (username, comment)
            if key not in seen:
                seen.add(key)
                user_names.append(username)
                user_comments.append(comment)

        except:
            continue

    print(f"Loop {i+1} | total tersimpan: {len(user_comments)}")

    driver.execute_script("""
        let scrollers = document.querySelectorAll('div');
        for (let s of scrollers) {
            if (s.scrollHeight > s.clientHeight) {
                s.scrollTop = s.scrollHeight;
                break;
            }
        }
    """)
    time.sleep(2)


# for i in range(scroll_count):
#     driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#     time.sleep(3)
#     print(f"Scroll ke-{i+1}")


# wait = WebDriverWait(driver, 30)

# username = wait.until(
#     EC.presence_of_element_located((By.NAME, "username"))
# )
# password = wait.until(
#     EC.presence_of_element_located((By.NAME, "password"))
# )

# username=driver.find_element(By.NAME,"username")
# username.send_keys ('horse.1397394')

# password =driver.find_element (By.NAME,"password")
# password.send_keys('417154Nu12')
# password.submit()


# time.sleep(3)



# driver.get(sys.argv[1])

# time.sleep(10)



# load "sys.argv[2]" comments 
# try:
#     load_more_comment = driver.find_element(By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[1]/div[1]/div[2]/section/main/div/div[1]/div/div[2]/div/div[2]/div/div/ul/li/div/button')
#     print("Found {}".format(str(load_more_comment)))
#     i = 0
#     while load_more_comment.is_displayed() and i < int(sys.argv[2]):
#         load_more_comment.click()
#         time.sleep(7)
#         load_more_comment = driver.find_element(By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[1]/div[1]/div[2]/section/main/div/div[1]/div/div[2]/div/div[2]/div/div/ul/li/div/button')
#         print(i)
#         print("Found {}".format(str(load_more_comment)))
#         i += 1
# except Exception as e:
#     print(e)
#     pass



# user_names = []
# user_comments = []
# comment = driver.find_elements(By.CLASS_NAME,'_a9ym')
# for c in comment:
#     container = c.find_element(By.CLASS_NAME,'_a9zr')
#     name = container.find_element(By.CLASS_NAME,'_a9zc').text
#     content = container.find_element(By.TAG_NAME,'span').text

# comments = driver.find_elements(By.XPATH, "//ul//li//div[@role='button']/../../..")

# for c in comments:
#     try:
#         name = c.find_element(By.XPATH, ".//a").text
#         content = c.find_element(By.XPATH, ".//span").text
#         user_names.append(name)
#         user_comments.append(content.replace('\n', ' ').strip())
#     except:
#         pass
#         content = content.replace('\n', ' ').strip().rstrip()
#         user_names.append(name)
#         user_comments.append(content)

# user_names.pop(0)
# user_comments.pop(0)
# print(user_names)
# print(user_comments)

# comment_blocks = driver.find_elements(By.XPATH, "//ul//li")

# for block in comment_blocks:
#     try:
#         username = block.find_element(By.XPATH, ".//a").text
#         comment = block.find_element(By.XPATH, ".//span").text

#         if username and comment:
#             user_names.append(username)
#             user_comments.append(comment.replace('\n', ' ').strip())
#     except:
#         continue

# user_names = []
# user_comments = []

# comment_blocks = driver.find_elements(
#     By.XPATH,
#     "//span[contains(@class,'_ap3a')]"
# )

# for u in comment_blocks:
#     try:
#         username = u.text.strip()

#         # naik ke parent komentar
#         parent = u.find_element(By.XPATH, "../../../..")

#         comment_span = parent.find_element(
#             By.XPATH,
#             ".//span[@dir='auto' and not(.//span[contains(@class,'_ap3a')])]"
#         )

#         comment = comment_span.text.strip()

#         if username and comment:
#             user_names.append(username)
#             user_comments.append(comment)

#     except Exception:
#         continue

# print("Jumlah username:", len(user_names))
# print("Jumlah komentar:", len(user_comments))

# user_names = []
# user_comments = []

# comment_containers = driver.find_elements(
#     By.XPATH,
#     "//div[.//span[contains(@class,'_ap3a')] and .//span[@dir='auto']]"
# )

# print("Total container komentar:", len(comment_containers))

# for c in comment_containers:
#     try:
#         username = c.find_element(
#             By.XPATH,
#             ".//span[contains(@class,'_ap3a')]"
#         ).text.strip()

#         comment = c.find_element(
#             By.XPATH,
#             ".//span[@dir='auto' and not(.//span[contains(@class,'_ap3a')])]"
#         ).text.strip()

#         if username and comment:
#             user_names.append(username)
#             user_comments.append(comment)

#     except Exception:
#         continue

# user_names = []
# user_comments = []

# # ambil container komentar utama
# comment_blocks = driver.find_elements(
#     By.XPATH,
#     "//div[.//span[contains(@class,'_ap3a')] and .//span[@dir='auto']]"
# )

# print("Total blok komentar:", len(comment_blocks))

# for block in comment_blocks:
#     try:
#         # USERNAME
#         username = block.find_element(
#             By.XPATH,
#             ".//span[contains(@class,'_ap3a')]"
#         ).text.strip()

#         # KOMENTAR = span dir='auto' di DIV TERAKHIR
#         comment = block.find_element(
#             By.XPATH,
#             "./div[last()]//span[@dir='auto']"
#         ).text.strip()

#         # FILTER UI / NON-KOMENTAR
#         if (
#             not comment
#             or comment.lower() in ["reply", "see translation"]
#             or "view all" in comment.lower()
#             or comment == username
#             or len(comment) < 10
#         ):
#             continue

#         user_names.append(username)
#         user_comments.append(comment)

#     except Exception:
#         continue


print("Jumlah username:", len(user_names))
print("Jumlah komentar:", len(user_comments))

for i in range(min(5, len(user_names))):
    print(user_names[i], "=>", user_comments[i])

# print("Jumlah username:", len(user_names))
# print("Jumlah komentar:", len(user_comments))

# for i in range(min(5, len(user_names))):
#     print(user_names[i], "=>", user_comments[i][:80])


# print("Jumlah username:", len(user_names))
# print("Jumlah komentar:", len(user_comments))

# for i in range(min(5, len(user_names))):
#     print(user_names[i], "=>", user_comments[i])

if user_names and user_comments:
    user_names.pop(0)
    user_comments.pop(0)

import excel_exporter
excel_exporter.export(user_names, user_comments)

driver.close()
