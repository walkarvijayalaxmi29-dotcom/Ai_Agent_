from pathlib import Path
# Step 1: Load the college policy document
document = Path("/home/walkarvijayalaxmi29/vijaya/data/college_policy.txt").read_text(encoding="utf-8")
# Step 2: Split the document into policy section chunks (skip title line)
chunks = [s.strip() for s in document.split("\n\n") if s.strip()]
policy_chunks = chunks[1:]
# Step 3: Read student question & extract meaningful keywords
question = input("Ask your college policy question: ")
stop_words = {"what","is","the","a","an","for","my","i","can","to","of","in","are","how","do","many"}
keywords = [w.strip("?.,!") for w in question.lower().split()
if w.strip("?.,!") and w.strip("?.,!") not in stop_words]
# Step 4: Score each chunk by matching keywords
best_chunk, best_score = "", 0
for chunk in policy_chunks:
    score = sum(1 for word in keywords if word in chunk.lower())
    if score > best_score:
        best_score, best_chunk = score, chunk
# Step 5: Display the retrieved section and grounded answer
print("\nSearching college policy...")
if best_score == 0:
 print("Sorry, I could not find this information in the policy.")
else:
 print("\nRelevant policy found:\n" + best_chunk)
 print("\nAnswer:\nAccording to the college policy, " + best_chunk.replace("\n", " "))