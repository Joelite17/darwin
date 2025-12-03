from flask import Flask, render_template, request
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

app = Flask(__name__)

def run_selenium_automation(query):
    # Setup Chrome driver
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # Run in background
    driver = webdriver.Chrome(service=service, options=options)
    
    try:
        # Example automation: Google search
        url = f"https://www.google.com/maps/search/{query}"
        driver.get(url)
        time.sleep(2)
        print(url)
        print(driver.title)
        
        # Get first result
        first_result = driver.find_element(By.CSS_SELECTOR, '[class="wEvh0b"]').text
        return first_result
    except Exception as e:
        return f"Error: {str(e)}"
    finally:
        driver.quit()

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/run", methods=["POST"])
def run():
    query = request.form.get("query")
    result = run_selenium_automation(query)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
