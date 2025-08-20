# debug_test.py - Test từng component riêng biệt

import os
import warnings
warnings.filterwarnings('ignore')

print("🔍 DEBUGGING JOB APPLICATION SYSTEM")
print("="*50)

# Test 1: Environment Variables
print("\n1️⃣ Testing Environment Variables...")
try:
    from dotenv import load_dotenv
    load_dotenv()
    
    openai_key = os.getenv("OPENAI_API_KEY", "")
    serper_key = os.getenv("SERPER_API_KEY", "")
    
    print(f"✅ OPENAI_API_KEY: {'Set' if openai_key else '❌ Missing'}")
    print(f"✅ SERPER_API_KEY: {'Set' if serper_key else '❌ Missing'}")
    
except Exception as e:
    print(f"❌ Environment setup error: {e}")

# Test 2: Required Files
print("\n2️⃣ Testing Required Files...")
required_files = ['fake_resume.md', 'custom_tools_selenium.py']
for file in required_files:
    if os.path.exists(file):
        print(f"✅ {file}: Found")
    else:
        print(f"❌ {file}: Missing")

# Test 3: Dependencies
print("\n3️⃣ Testing Dependencies...")
dependencies = [
    'crewai', 'crewai_tools', 'selenium', 
    'webdriver_manager', 'bs4', 'tiktoken'
]

for dep in dependencies:
    try:
        __import__(dep)
        print(f"✅ {dep}: Installed")
    except ImportError:
        print(f"❌ {dep}: Missing - pip install {dep}")

# Test 4: Chrome Driver
print("\n4️⃣ Testing Chrome Driver...")
try:
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from webdriver_manager.chrome import ChromeDriverManager
    from selenium.webdriver.chrome.service import Service
    
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=opts)
    driver.get("https://httpbin.org/get")
    print("✅ Chrome Driver: Working")
    driver.quit()
    
except Exception as e:
    print(f"❌ Chrome Driver error: {e}")

# Test 5: Custom Tool Import
print("\n5️⃣ Testing Custom Tool...")
try:
    from custom_tools_selenium import read_website_content
    print("✅ Custom tool: Imported successfully")
    
    # Test với URL đơn giản
    test_url = "https://httpbin.org/get"
    result = read_website_content.func(test_url)
    print(f"✅ Tool execution: Success (length: {len(result)} chars)")
    
except Exception as e:
    print(f"❌ Custom tool error: {e}")

# Test 6: CrewAI Import
print("\n6️⃣ Testing CrewAI Components...")
try:
    from crewai import Agent, Crew, Task
    from crewai_tools import FileReadTool, SerperDevTool
    print("✅ CrewAI: All components imported")
    
    # Test simple agent creation
    test_agent = Agent(
        role="Test Agent",
        goal="Test goal",
        backstory="Test backstory"
    )
    print("✅ Agent creation: Success")
    
except Exception as e:
    print(f"❌ CrewAI error: {e}")

print("\n" + "="*50)
print("🎯 NEXT STEPS:")
print("1. Fix any ❌ errors above")
print("2. Create missing files")
print("3. Install missing dependencies")
print("4. Verify API keys in .env file")
print("5. Run your main script again")