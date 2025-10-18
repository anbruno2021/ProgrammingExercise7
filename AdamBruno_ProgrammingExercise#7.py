# this program takes a paragraph input from the user, splits it into sentences, 
# displays each sentence, and counts the total number of sentences using regex features.

import re

# constant for regex pattern to match sentences
SENTENCE_PATTERN = r'\s*(?:\d*\s*)?[A-Z0-9].*?[.!?]'

# function to get paragraph input from user
def get_paragraph():
    # prompt user to enter a paragraph
    paragraph = input("Please enter a paragraph: ")
    return paragraph

# function to split paragraph into sentences using regex
def split_paragraph(paragraph):
    # use re.findall with the sentence pattern to capture sentences
    sentences = re.findall(SENTENCE_PATTERN, paragraph)
    return sentences

# function to display sentences and count
def display_sentences(sentences):
    # display each sentence individually
    print("\nIndividual sentences:\n")
    for index, sentence in enumerate(sentences, start=1):
        print(f"{index}. {sentence.strip()}")

    # display total count of sentences
    print(f"\nTotal number of sentences: {len(sentences)}")

# main function to run the program
def main():
    # get paragraph from user
    paragraph = get_paragraph()

    # split paragraph into sentences
    sentences = split_paragraph(paragraph)

    # display sentences and total count
    display_sentences(sentences)

# call main to execute the program
if __name__ == "__main__":
    main()
