from platform import node


class linkedlist:
    def __init__(self):
        self.head = None
    def insert_at_beginning(self,data):
        new_node= node(data)
        new_node.next=self.head
        self.head=new_node


    def delete_node(self ,key):
        temp=self.head

        #case1:head node contains the key
        if temp and temp.data==key:
            self.head=temp.next #move head forward
            temp=None
            return

        #case2: search for key in remaing nodes
        prev=None 
        while temp and temp.data!=key:
            prev=temp
            temp=temp.next

            #key not found
            if temp is None:
                print(f"node{key} not found.")
                return
            
            #unlink the node
            prev.next=temp.next  #bypass the node to delete
            temp=None
            print(f"node{key} deleted.")

            def display(self):
                temp=self.head
                while temp:
                    print(temp.data,end="->")
                    temp=temp.next
                    print("none")                  

