from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs):
        groups = defaultdict(list)

        for word in strs:
            # Sort the word to create a unique key
            key = "".join(sorted(word))

            # Add the original word to its group
            groups[key].append(word)

        # Return all the grouped anagrams
        return list(groups.values())
    
# Code Explanation (Line by Line)
# Create dictionary
# groups = defaultdict(list)

# Instead of checking:

# if key not in groups:

# defaultdict(list) automatically creates an empty list for a new key.

# Example:

# groups["abc"]

# becomes

# []

# without raising an error.

# Loop through each word
# for word in strs:

# Example

# eat

# tea

# tan

# ...
# Sort the word
# key = "".join(sorted(word))

# sorted(word) returns a list of characters:

# sorted("eat")

# returns

# ['a', 'e', 't']

# "".join(...) combines them into a string:

# "aet"
# Add to dictionary
# groups[key].append(word)

# Example

# groups["aet"]

# becomes

# ["eat","tea","ate"]
# Return result
# return list(groups.values())

# Dictionary

# {
# "aet":["eat","tea","ate"],
# "ant":["tan","nat"]
# }

# Values are

# [
# ["eat","tea","ate"],
# ["tan","nat"]
# ]