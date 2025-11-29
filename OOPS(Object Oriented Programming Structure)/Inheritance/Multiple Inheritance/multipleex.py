#.....................................................................................................

# Multiple inheritance

#................................................................................................

class hospital:
    def __init__(self,hosp_name,add):
        self.hosp_name=hosp_name
        self.add=add

class doctor:
    def __init__(self,doc_name,spec):
        self.doc_name=doc_name
        self.spec=spec

class patient(hospital,doctor):
    def __init__(self,hosp_name,add,doc_name,spec,pat_name,disease,bill):
        hospital.__init__(self,hosp_name,add)
        doctor.__init__(self,doc_name,spec)
        self.pat_name=pat_name
        self.disease=disease
        self.bill=bill

    def show(self):
        print(f"""Hospital Name: {self.hosp_name} Address: {self.add} Doctor Name: {self.doc_name} Specialization: {self.spec}
               Patient Name: {self.pat_name} Disease: {self.disease} Bill: {self.bill}""")                
        
p=patient("Apollo","Pune","Dr. Smith","Cardiologist","ketan","Heart Disease",150000)
p.show()

#................................................................................................