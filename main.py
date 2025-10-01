from parser_news import SmartNewsParser
import time

def print_fresh_news(news_item):
    """Вывод только свежих новостей с индикацией"""
    freshness_icon = "🔥" if any(word in news_item['time'].lower() for word in ['только что', 'минут', 'сейчас']) else "🆕"
    
    print(f"{freshness_icon} СВЕЖАЯ НОВОСТЬ [{news_item['domain']}] {news_item['time']}")
    print(f"📰 {news_item['title']}")
    print(f"🔗 {news_item['link']}") #Ссылка
    print("-" * 80)


def main():
    monitor = SmartNewsParser()
    monitor.add_callback(print_fresh_news)
    
    # Основные новостные сайты
    news_sites = [
        'https://lenta.ru',
        'https://ria.ru',
        'https://www.rbc.ru',
        'https://www.kommersant.ru',
        'https://tass.ru'
    ]
    
    print("🔥 ЗАПУСК МОНИТОРА СВЕЖИХ НОВОСТЕЙ")
    print("Отслеживание новостей, опубликованных в течение последнего часа")
    print("=" * 80)
    
    try:
        # Более частые проверки для свежих новостей
        monitor.start_monitoring(news_sites, interval=20)
        
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n⏹️ Остановка монитора свежих новостей...")
        monitor.stop_monitoring()

if __name__ == "__main__":
    main()