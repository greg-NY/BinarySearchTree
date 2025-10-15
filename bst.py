class Node:
    """
    implements Node class
    """
    def __init__(self, key):
        self.left = None
        self.right = None
        self.key = key
  
class BinarySearchTree:
    """implements BinarySearchTree Class,
    which uses the binary search algorithm
    """
    def __init__(self):
        self.root = None
  
    def is_empty(self):
        """returns True if empty,
        else returns False
        """
        return self.root is None
    
    def insert(self, key):
        """inserts a key in the BST
        """
        if self.is_empty():
            self.root = Node(key)
        else:
            current = self.root
            #traverses down the BST
            while current.left or current.right:
                if key == current.key: #if node is found
                    raise ImplementationError()
                elif key < current.key:
                    current = current.left
                else: 
                    current = current.right
            
            #checks if should append to left or right branch
            if key == current.key:
                raise ImplementationError()
            elif key < current.key:
                current.left = Node(key)
            else:
                current.right = Node(key)
            
    def search(self, key: int) -> bool:
        """searching for a target key in the BST involves traversing the tree
        """
        if self.is_empty():
            return False
        else:
            current = self.root
            while current:
                #binary search algorithm
                if key == current.key: #if node is found
                    return True
                elif key < current.key:
                    current = current.left
                else: 
                    current = current.righti

            return False


tree = BinarySearchTree()
tree.insert(10)
tree.insert(5)
tree.insert(20)
print(tree.search(5) is True)
print(tree.search(25) is False)




        
        
            