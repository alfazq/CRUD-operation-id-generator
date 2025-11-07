class studentManagement:
    def __init__(self):
        self.students={}
        self.start=1000
        self.gen=self.id_generator()



    def id_generator(self ):
        #id generator
        while True:
            yield self.start
            self.start+=1


    def create(self,name,age):
        self.name=name
        self.age=age
        #create student id with name.
        stdid=(next(self.gen))
        self.students[stdid]=[name,age]
        print("Student added succesfully:",stdid,"-",name,"-",age,"\n")
        
    def read(self):
         
        if self.students:
            print("S_ID\tName\t   Age")
            print("------------------------------")
            for i in self.students:
                print(i,"\t",self.students[i],"\n")
        else:
            print("no student found.")

    def update(self,id,new_name):
        if id in self.students:
            self.students[id]=[new_name,self.age]
            print("updated sucessfully.")
        else:
            print("ID not found.")
        
    def delete(self,id):
        if id in self.students:
            del self.students[id]
            print(id,"Student deleted succesfully.")
        else:
            print("Student ID bot found.")





obj=studentManagement()


while True:
    print("------------------")
    print("1.To create a student.")
    print("2.To update a student.")
    print("3.To read a student.")
    print("4.To delete a student.")
    print("5.exit")

    opt=int(input("Enter a number of your choice:"))
    match opt:
        case 1:
            a=input("Enter a student name:")
            b=input("Enter a student age:")
            obj.create(a,b)
        case 2:
            a=int(input("Enter a student ID:"))
            obj.update(a)
        case 3:
            obj.read()

        case 4:
            a=int(input("Enter a student ID:"))
            obj.delete(a)
        case 5:
            print("Stop crud operation.")
            break
        case _:
            print("invalid choice:")
            break

