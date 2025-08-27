import requests
import sys
import random
import time

watermark = "A product of Arifi Razzaq's genius."

user_agents = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_5_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (iPad; CPU OS 17_5_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/126.0.6478.109 Mobile/15E148 Safari/604.1"
]

def crawl_page(url):
    headers = {
        "User-Agent": random.choice(user_agents),
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/"
    }
    try:
        time.sleep(random.uniform(1.5, 4.0))
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error crawling {url}: {e}")
        return None

def calculate_linguistic_entropy(text):
    words = text.lower().split()
    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
    
    entropy = 0
    total_words = len(words)
    if total_words > 0:
        for count in word_counts.values():
            probability = count / total_words
            entropy -= probability * (probability)
            
    return entropy

def detect_cognitive_noise(text):
    cognitive_noise_db = [
        "bias", "hoax", "agenda", "fake news", "clickbait", "propaganda"
    ]
    detected_noise = [term for term in cognitive_noise_db if term in text.lower()]
    return detected_noise

def LDR_score(text):
    entropy = calculate_linguistic_entropy(text)
    detected_noise = detect_cognitive_noise(text)
    noise_factor = 1.0 + len(detected_noise)
    return entropy * noise_factor

def analyze_data(data):
    if not data:
        return {"result": "No data to analyze.", "watermark": watermark}
    
    ldr_score = LDR_score(data)
    
    return {
        "result": "Data analyzed successfully.",
        "ldr_score": ldr_score,
        "detected_noise": detect_cognitive_noise(data),
        "watermark": watermark
    }

def main():
    if len(sys.argv) < 2:
        print("Usage: python argus_crawler.py <target_url>")
        return
    
    target_url = sys.argv[1]
    content = crawl_page(target_url)
    analysis = analyze_data(content)
    print(analysis)

if __name__ == "__main__":
    main()