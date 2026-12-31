class Solution:
    def deleteNode(self, root, key):
        parent,node=None,root
        while node and node.val!=key:
            parent,node=node,node.left if key<node.val else node.right
        if not node: return root
        repl=node.left or node.right
        if node.left and node.right:
            repl=node.right; cur=repl
            while cur.left: cur=cur.left
            cur.left=node.left
        if not parent: return repl
        if parent.left is node: parent.left=repl
        else: parent.right=repl
        return root