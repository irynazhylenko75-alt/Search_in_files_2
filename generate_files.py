
import random

# Sentences
sentences = [
    "In 2027, artificial intelligence is becoming an essential part of everyday life.",
    "Many companies use AI to improve their services and automate business processes.",
    "Cybersecurity is one of the most important challenges in the digital world.",
    "Cloud computing allows people to access information from anywhere in the world.",
    "Smart technologies are changing the way people work, communicate and learn.",
    "Data protection and online privacy are becoming increasingly important.",
    "Modern software helps businesses analyze large amounts of information.",
    "Technology continues to create new opportunities for education and innovation.",
    "Python remains a popular programming language for artificial intelligence and data analysis.",
    "Digital transformation is influencing almost every industry in 2027.",
    "Robots are becoming more advanced and useful in different industries.",
    "Machine learning helps computers identify patterns in large datasets.",
    "Businesses are investing more money in digital technologies.",
    "Virtual reality creates new opportunities for education and entertainment.",
    "Artificial intelligence can help doctors analyze medical information.",
    "Companies are developing new solutions to protect digital information.",
    "Online education is becoming more accessible thanks to modern technologies.",
    "Automation helps employees complete repetitive tasks more efficiently.",
    "The Internet of Things connects smart devices around the world.",
    "New technologies are changing the future of transportation and communication."
]

# Number of files
number_of_files = 3

# Size
file_size_mb = 50

for i in range(1, number_of_files + 1):
    filename = f"file{i}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        while file.tell() < file_size_mb * 1024 * 1024:
            sentence = random.choice(sentences)
            file.write(sentence + "\n")

    print(f"{filename} created successfully")

print("All files have been generated!")
