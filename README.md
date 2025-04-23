# HateSpeechDetector
A Hate Speech Detector



AI Use: what could be causing this error File "\HateSpeechDetector\method1.py", line 149, in <module>
    hate = load(os.path.join('hate_training.txt'), stop_words)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "\HateSpeechDetector\method1.py", line 121, in load
    text = f.read().split('===')
           ^^^^^^^^
  File "\anaconda3\Lib\encodings\cp1252.py", line 23, in decode
    return codecs.charmap_decode(input,self.errors,decoding_table)[0]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
UnicodeDecodeError: 'charmap' codec can't decode byte 0x9d in position 7970: character maps to <undefined>


ChatGPT said:
Ah, this is a common and annoying one—you're running into a UnicodeDecodeError because Python is using the default Windows encoding (cp1252), but your file probably contains characters that aren't valid in that encoding (like fancy quotes, emojis, or special symbols).

✅ How to Fix It
In your load() function, when opening files, you should explicitly set the encoding to one that can handle more characters, like 'utf-8' or 'latin1'.

👉 Here's the fix:
Update this line in your load() function:

❌ Current:
python
Copy
Edit
with open(fname) as f:
✅ Change to:
python
Copy
Edit
with open(fname, encoding='utf-8', errors='ignore') as f:
'utf-8' is the most universal encoding.

errors='ignore' ensures that if there are still bad characters, it just skips them instead of crashing.

🛠 Example:
python
Copy
Edit
def load(fname, stop_words):
    """
    Load, tokenize and clean a text file
    Removes uninformative words called "stop words" from the text
    """
    with open(fname, encoding='utf-8', errors='ignore') as f:
        text = f.read().split('===')

    tokens = []
    for doc in text:
        tok = re.split(r'[ \n\t.,:!\?\;\-\“\”\(\)]+', doc.lower())
        tok = [t for t in tok if t != '' and t not in stop_words]
        tokens.append(tok)

    return tokens
Let me know if you want to automatically detect the encoding (there's a library for that too), but this quick change should fix it right away!