class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights)-1

        rh = heights[r]
        lh = heights[l]
        maxarea = 0

        while l < r:
            curarea = min(rh,lh) * (r-l)
            maxarea = max(maxarea,curarea)

            if lh < rh:
                l+=1
                while heights[l] <= lh and l<r:
                    l += 1
                lh = heights[l]

            elif lh > rh:
                r-=1
                while heights[r] <= rh and l<r:
                    r -= 1
                rh = heights[r]

            else:
                l += 1
                lh = heights[l]

        return maxarea