

FILE="words.txt"
URL="https://raw.githubusercontent.com/david47k/top-english-wordlists/refs/heads/master/top_english_nouns_lower_10000.txt"

echo "----------Analyzing word list...----------"

if [ ! -f "$FILE" ]; then
    echo "Word list not found. Downloading..."
    curl -k "$URL" | awk 'length($0)==5' | head -n 8000 > "$FILE"
    echo "Wordlist succsessfully downloaded."
else 
    echo "Wordlist $FILE is already present."
fi 


WORD_COUNT=$(wc -l < "$FILE")
echo "Total number of words in the list: $WORD_COUNT"

echo "----------Top 10 LETTERS----------"

cat "$FILE" | grep -o '[a-z]' | sort | uniq -c | sort -nr | head -n 10

echo "----------END OF WORKING----------"
