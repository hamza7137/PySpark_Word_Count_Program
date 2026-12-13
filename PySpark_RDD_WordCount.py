from pyspark import SparkContext

# Initialize SparkContext
sc = SparkContext("local", "PySpark_Word_Count_Program")

# Read the input text file
input_file = sc.textFile(r"D:\Hamza\PREPZEE - AWS DE\PySpark_Word_Count_Program\input.txt")

# Split each line into words
words = input_file.flatMap(lambda line: line.split(" "))

# Count the occurrences of each word

'''Description:
The map() transformation converts each word into a key-value pair (word, 1),
where 1 represents one occurrence of that word.

The reduceByKey() transformation combines the values associated with identical
keys by adding them together, producing the total frequency of each word.'''

word_counts = words.map(lambda word: (word, 1)).reduceByKey(lambda a, b: a + b)

# Save the word counts to an output file
word_counts.saveAsTextFile(r"D:\Hamza\PREPZEE - AWS DE\PySpark_Word_Count_Program\output")

# Stop SparkContext
sc.stop()