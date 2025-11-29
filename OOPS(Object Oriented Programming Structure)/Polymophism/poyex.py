#................................................................................................

# class MathUtil {
#     int add(int a, int b) { return a + b; }
#     double add(double a, double b) { return a + b; } // same name, different types
# }

# public class Test {
#     public static void main(String[] args) {
#         MathUtil m = new MathUtil();
#         System.out.println(m.add(2, 3));     // calls int version
#         System.out.println(m.add(2.5, 3.5)); // calls double version
#     }
# }

#................................................................................................

# default argument or *args

#................................................................................................

def sum(*args):
    total=0
    for i in args:
        total=total+i
    print("total=",total)


sum(2,3)  #5
sum(3,4,5)#12
sum(10,20,30,40,50)#150
sum(7,6,5,4,3,2)


#..................................................................................................

# To perform multiplication of all elements

def multiply(*args):
    resul=1
    for i in args:
        result=result*i
    print("product =", result)

multiply(2,3)
multiply(3,4,5)
multiply(6,7,8,9)
multiply(1,2,3,4,5)


#..................................................................................................

#def person(*args):
#    print(args[2]) #martin

# person("john","blake","martin","tiger")

#..................................................................................................

#**kwrgs-(arbitary keyword arguments)

def person(**kwrgs):
    #print(kwrgs)
    print(kwrgs['fname'])#john

person(fname='john',lname='deo')

#.................................................................................................

# To display youngest and oldest person

def person1(**kwrgs):
    print(kwrgs)

person1(age=[('john',34),('tiger',64),('blake',78),('scott',27)])

#.................................................................................................

