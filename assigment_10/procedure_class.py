class Procedure:
   
    def __init__(self, procedure_name, procedure_date, \
                 practitioner, charge):
        
        self.__procedure_name = procedure_name
        self.__procedure_date = procedure_date
        self.__practitioner = practitioner
        self.__charge = charge
        
    #  Mutators 
    def set_procedure_name(self, name):
        self.__procedure_name = name
        
    def set_procedure_date(self, date):
        self.__procedure_date = date
        
    def set_practitioner(self, practitioner):
        self.__practitioner = practitioner
        
    def set_charge(self, charge):
        self.__charge = charge
        
    # ACCESSORS
    def get_procedure_name(self):
        return self.__procedure_name
        
    def get_procedure_date(self):
        return self.__procedure_date
        
    def get_practitioner(self):
        return self.__practitioner
        
    def get_charge(self):
        return self.__charge

 
    def __str__(self):
        return f"--- Procedure Details ---\n" \
               f"Procedure: {self.get_procedure_name()}\n" \
               f"Date: {self.get_procedure_date()}\n" \
               f"Practitioner: {self.get_practitioner()}\n" \
               f"Charge: ${self.get_charge():,.2f}"