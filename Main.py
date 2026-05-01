from transformers import pipeline

# Load summarization model
summarizer = pipeline("summarization")

print("AI Text Summarizer")
print("Enter text (type 'exit' to quit)\n")

while True:
    text = input("Input: ")

    if text.lower() == "exit":
        break

    if len(text.strip()) == 0:
        print("Please enter some text.\n")
        continue

    # Generate summary
    summary = summarizer(text, max_length=50, min_length=20, do_sample=False)

    print("\nSummary:")
    print(summary[0]['summary_text'])
    print("\n" + "-"*50 + "\n")
