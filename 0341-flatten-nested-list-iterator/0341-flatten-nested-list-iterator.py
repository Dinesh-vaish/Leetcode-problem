# """
# This is the interface that allows for creating nested lists.
# You should not implement it, or speculate about its implementation
# """
#class NestedInteger:
#    def isInteger(self) -> bool:
#        """
#        @return True if this NestedInteger holds a single integer, rather than a nested list.
#        """
#
#    def getInteger(self) -> int:
#        """
#        @return the single integer that this NestedInteger holds, if it holds a single integer
#        Return None if this NestedInteger holds a nested list
#        """
#
#    def getList(self) -> [NestedInteger]:
#        """
#        @return the nested list that this NestedInteger holds, if it holds a nested list
#        Return None if this NestedInteger holds a single integer
#        """

class NestedIterator(object):
    def __init__(self, nestedList):
        self.ans = []
        self.idx = 0
        self.flatten_list(nestedList)
    def next(self):
        value = self.ans[self.idx]
        self.idx += 1
        return value
        
    def hasNext(self):
        return self.idx < len(self.ans)
    
    def flatten_list(self, nestedList):
        for item in nestedList:
            if item.isInteger():
                self.ans.append(item.getInteger())
            else:
                self.flatten_list(item.getList())




# Your NestedIterator object will be instantiated and called as such:
# i, v = NestedIterator(nestedList), []
# while i.hasNext(): v.append(i.next())