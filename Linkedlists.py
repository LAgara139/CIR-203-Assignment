class StudentLinkedList:
    def_init_(self):
    self.node = {}
    self.head=None
    def add_student(self,admission_no,name,grades):   
        new_node={
            "name":name,
            "grades":grades,
            "next":None
        }
        self.nodes[admission_no]=new_node
        if self.head is None:
            self.head=admission_no
        else:
            current=self.head
            while self.nodes[current]["next"]
            is not None:
            current=self.nodes[current]["next"]
            self.nodes[current]["next"]=admission_no
            def display(self):
                    "Display all students"
                    current = self.head
                    while current is not None:
                        node=self.nodes[current]
                        print(f"Admission No:{current}")
                        print(f"Name:{node['name']}")
                        print(f"Grades:{node['grades']}")
                        print("-"*30)
                        current=node["next"]
            students=StudentLinkedList()
            students.add_student("CIM005","Alice Auth",[78,82,50]) 
            students.add_student("CIM003","Jane Smith",[78,92,70]) 
            students.add_student("CIM006","Cynthia Wan",[68,34,90]) 
                       
            students.display()                                   