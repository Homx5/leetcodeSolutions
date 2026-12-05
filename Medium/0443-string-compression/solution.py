class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        rees = []
        i = 0
        
        while i < len(chars):
            count = 1
            # Count how many times chars[i] repeats right after it
            while i + 1 < len(chars) and chars[i] == chars[i + 1]:
                count += 1
                i += 1
            
            # Add the character
            rees.append(chars[i])
            
            # Add each digit of count if greater than 1
            if count > 1:
                rees.extend(list(str(count)))
                
            i += 1

        # Copy the result back into chars in-place
        chars[:len(rees)] = rees
        return len(rees)
