from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time

options = Options()
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

url = "https://www.topcv.vn/viec-lam/technical-lead-ai-data-science-data-engineering/1834082.html?ta_source=JobSearchList_LinkDetail&u_sr_id=J9cSeRCEzKq52DRl5n8eiQcbbIsvjG07oLYEUrgL_1755656287"

try:
    driver = webdriver.Chrome(options=options)
    driver.get(url)
    time.sleep(5)
    
    html = driver.page_source
    soup = BeautifulSoup(html, 'html.parser')
    
    # Xóa thẻ không cần thiết
    for tag in soup(["script", "style", "nav", "header", "footer"]):
        tag.decompose()
    
    # Lấy text và tách thành dòng
    text = soup.get_text(separator='\n', strip=True)
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    
    # Bỏ 150 dòng đầu, lấy từ dòng 151-500
    selected_lines = lines[150:500]  # Index 150 = dòng 151
    
    print(f"Tổng số dòng: {len(lines)}")
    print(f"Lấy từ dòng 151-500: {len(selected_lines)} dòng")
    print("\n=== NOI DUNG TU DONG 151-500 ===")
    
    for i, line in enumerate(selected_lines, 151):
        print(f"{i}: {line}")
    
    driver.quit()
    
except Exception as e:
    print(f"Lỗi: {e}")