import requests
from bs4 import BeautifulSoup
from task_2_param_logger import logger

@logger('scraping_results.log')
def get_habr_articles(query):
    """Функция ищет статьи на Хабре по ключевому слову"""
    url = f"https://habr.com/ru/search/?q={query}"
    response = requests.get(url)
    
    if response.status_code != 200:
        return "Ошибка запроса"
        
    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.find_all('h2', class_='tm-title')
    
    titles = [article.text.strip() for article in articles]
    return f"Найдено {len(titles)} статей"

if __name__ == '__main__':
    print(get_habr_articles('python'))
    print(get_habr_articles('декораторы'))