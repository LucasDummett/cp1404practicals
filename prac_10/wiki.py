import wikipedia

title = input("Enter page title: ").strip()
while title != "":
    try:
        page = wikipedia.page(title, auto_suggest=False)
        print(f"{page.title}")
        print(f"{page.summary}")
        print(f"{page.url}")
    except wikipedia.exceptions.PageError:
        print(f'Page id "{title}" does not match any pages. Try another id!')
    except wikipedia.exceptions.DisambiguationError as e:
        print("We need a more specific title. Try one of the following, or a new search:")
        print(e.options)
    title = input("Enter page title: ").strip()
print("Thank you.")
