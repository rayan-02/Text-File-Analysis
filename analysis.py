
def read_file(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        return file.read()


def count_lines(text):
    return len(text.splitlines())


def count_words(text):
    return len(text.split())


def count_characters(text):
    return len(text)


def word_frequency(text):
    words = text.lower().split()

    frequencies = {}

    for word in words:
        word = word.strip(".,!?")

        if word in frequencies:
            frequencies[word] += 1
        else:
            frequencies[word] = 1

    return frequencies


def top_words(freq_dict):
    items = list(freq_dict.items())

    items.sort(key=lambda item: item[1], reverse=True)

    return items[:5]


def main():
    file_name = input("File Location: ")

    try:
        text = read_file(file_name)

        print("\n----- TEXT FILE ANALYSIS -----\n")

        print("Total Lines:", count_lines(text))
        print("Total Words:", count_words(text))
        print("Total Characters:", count_characters(text))

        print("\nTop 5 Most Common Words:")

        frequencies = word_frequency(text)

        for word, count in top_words(frequencies):
            print(f"{word}: {count}")

    except FileNotFoundError:
        print("File not found!")


main()
