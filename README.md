# 📝 Text Analyzer Tool (Python)

A simple but powerful Python script that analyzes a `.txt` file and gives the following insights:

## 🔍 Features
- Total word count
- Total sentence count
- Most common words (excluding basic stopwords)
- Average word length
- Estimated reading time

## 📁 How to Use

1. Place your `.txt` file in the same folder
2. Set the filename in the script (`sample_text.txt`)
3. Run the script:

```bash
python text_analyzer.py

📦 Example Output

Word Count: 25  
Sentence Count: 4  
Top 5 Most Common Words:  
world: 1, changing: 1, ...  
Average Word Length: 4.64 characters  
Estimated Reading Time: 0.12 minutes  

💻 Built With
Python 3

re (Regex)

collections.Counter