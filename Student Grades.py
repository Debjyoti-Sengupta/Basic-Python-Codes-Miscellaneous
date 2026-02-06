i=0; j=0; Coursedets=[]; CourseCode=[]; CourseName=[]; Sem=[]; Yr=[]; Inst=[]; Roll=[]; Name=[]; Grade=[];
Gradelist={'A':10,'AB':9,'B':8,'BC':7,'C':6,'CD':5,'D':4};
if input()=='Courses':
    while input()!='Students':
        #CourseCode[i],CourseName[i],Sem[i],Yr[i],Inst[i]=input().split('~')
        Coursedets.append(input())
        
    while input()!='Grades':
        x,y=input().split('~')
        Roll.append(x)
        Name.append(y)
        
    Roll2Name={}
    for i in range(len(Roll)):
        Roll2Name[Roll[i]]=Name[i]

    Stud={}
    
    while input()!='EndOfInput':
        a,b,c,d,e=input().split('~')
        #CourseCode.append(a); Sem.append(b); Yr.append(c); Roll.append(d); Grade.append(e)
        grade=int(Gradelist[e])
        Stud[d]={}
        Stud[d][a]=grade
    rollsort=sorted(Stud.keys())
    for n in rollsort:
        sum=0
        for k in Stud[n].keys():
            sum=sum+Stud[n][k]
        gpa=sum/len(Stud[n].keys())
        print(n,Roll2Name[n],gpa,sep="~")

