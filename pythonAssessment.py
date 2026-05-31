import re
from collections import Counter

# Sample Data


ARTICLE = """ACME Inc. Unveils Revolutionary Apple Pie Machine, Transforming Baking with Automation

ACME Inc., a leading innovator in culinary technology, has launched a groundbreaking new device that promises to revolutionize the way apple pies are made. Dubbed the "Apple Pie Master," this machine combines cutting-edge robotics with artificial intelligence to automate the entire pie-making process, from peeling and slicing apples to mixing dough and baking the perfect pie.

The Apple Pie Master is designed to make the art of baking more accessible and efficient. It uses advanced sensors and machine learning algorithms to ensure that each pie is baked to perfection, adjusting temperature and baking time based on the specific type of apple used. With a press of a button, anyone can now produce a bakery-quality apple pie in the comfort of their own home.

ACME Inc. CEO, John Smith, expressed his enthusiasm for the new product: "We believe that everyone deserves to enjoy a delicious homemade apple pie, regardless of their baking skills. The Apple Pie Master is our way of making that dream a reality." He further added that the machine is not just for home use, but also has potential applications in the food service industry.

The Apple Pie Master comes with a range of features designed to make the baking experience even more enjoyable. It includes a built-in recipe library with over 50 apple pie recipes from around the world. Users can also connect the machine to their smartphones via a dedicated app, allowing them to control and monitor the baking process remotely.

Despite its advanced features, the Apple Pie Master is surprisingly easy to use. ACME Inc. has made sure that the machine is user-friendly, with clear instructions and an intuitive interface. The machine also includes a self-cleaning function, making maintenance a breeze.

The Apple Pie Master is currently available for purchase on the ACME Inc. website and select retail stores. It is priced at $299.99 and comes with a one-year warranty. ACME Inc. is also offering a limited-time discount of 10% for early adopters.

In conclusion, the Apple Pie Master by ACME Inc. represents a significant leap forward in home baking technology. It is a testament to the company's commitment to innovation and its desire to make everyday tasks more efficient and enjoyable. With its advanced features and user-friendly design, the Apple Pie Master is set to become an essential kitchen appliance for apple pie lovers everywhere."""


# Functions

def count_specific_word(text: str, word: str) -> int:
    # Counts how many times a word appears (case-insensitive)
    if not text or not word:
        return 0
    words = re.findall(r"[a-zA-Z']+", text.lower())
    return words.count(word.lower())


def identify_most_common_word(text: str) -> str | None:
    # Finds the most frequent word in the text
    if not text.strip():
        return None
    words = re.findall(r"[a-zA-Z']+", text.lower())
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text: str) -> float:
    # Calculates average word length, ignoring punctuation
    if not text.strip():
        return 0
    words = re.findall(r"[a-zA-Z]+", text)
    if not words:
        return 0
    return sum(len(w) for w in words) / len(words)


def count_paragraphs(text: str) -> int:
    # Counts paragraphs separated by empty lines
    if not text.strip():
        return 1
    paragraphs = re.split(r"\n\s*\n", text.strip())
    return sum(1 for p in paragraphs if p.strip())


def count_sentences(text: str) -> int:
    # Counts sentences based on '.', '!', and '?'
    if not text.strip():
        return 1
    sentences = re.findall(r"[^.!?]+[.!?]", text)
    count = len([s for s in sentences if s.strip()])
    return count if count > 0 else 1


# Execution and Basic Output

if __name__ == "__main__":
    SEARCH_WORD = "apple"

    print("--- TEXT ANALYSIS REPORT ---")
    print(f"Target Word Count ('{SEARCH_WORD}'): {count_specific_word(ARTICLE, SEARCH_WORD)}")
    print(f"Most Common Word: {identify_most_common_word(ARTICLE)}")
    print(f"Average Word Length: {calculate_average_word_length(ARTICLE):.2f} characters")
    print(f"Total Paragraphs: {count_paragraphs(ARTICLE)}")
    print(f"Total Sentences: {count_sentences(ARTICLE)}")
    print("-" * 28)