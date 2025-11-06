import feedparser
import webbrowser


def main():
    # Print available news websites
    print("--Security News Website List--")
    print("[0]: TheHackerNews")
    print("[1]: ThreatPost")
    print("[2]: NakedSecurity")

    # RSS feed URLs for the news websites
    website_list = ("https://feeds.feedburner.com/TheHackersNews", "https://threatpost.com/feed", "https://nakedsecurity.sophos.com/feed")

    # Ask user to select a website
    website_input = int(input("Enter website by number (0-2): "))

    # Parse the RSS feed from the selected website
    NewsFeed = feedparser.parse(website_list[website_input])
    
    article_list = [] #To store article titles
    article_link = [] #To store article links
    
    #Get the first 5 articles from the feed
    for i in range(5):
        article = NewsFeed.entries[i]
        titles = article.title
        link = article.link
        article_link.append(link)
        article_list.append(titles)
    
    #Display the article titles
    article_num = 1
    for article in article_list:
        print('[{}] {}'.format(str(article_num), article))
        article_num += 1

    #Let user choose an article to open
    article_link_click = False
    while not article_link_click:
        user_click = int(input("Choose the link you want to open (1-5): "))
        webbrowser.open(article_link[user_click-1])
        article_link_click = True

main()
