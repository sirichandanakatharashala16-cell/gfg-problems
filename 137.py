# Sort Strings Ignoring Case

class Solution:
    def sortByComparator(self, arr: list[str]) -> None:
        # code here
        arr.sort(key=str.lower)
        return arr
