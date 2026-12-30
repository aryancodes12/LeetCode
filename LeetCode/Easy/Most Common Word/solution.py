class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        cleaned = re.sub(r"[^a-zA-Z]", " ", paragraph).lower()
        banned_set = set(banned)
        counts = Counter(
            word for word in cleaned.split() if word not in banned_set
        )
        
        return counts.most_common(1)[0][0]