# public Map<String, Integer> countWordLengths(List<String> words) {
#     return words.stream()
#         .filter(w -> w != null && !w.isBlank())
#         .map(String::trim)
#         .distinct()
#         .collect(Collectors.toMap(
#             w -> w,
#             String::length
#         ));
# }

words = ["  api ", "", " java", "  ", "python "]
word_lengths = {word.strip(): len(word.strip()) for word in words if word.strip()}
print(f"Word lengths: {word_lengths}")
