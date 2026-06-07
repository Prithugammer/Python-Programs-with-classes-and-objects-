class DeliveryPartner:
    def __init__(self,name,partner_id,deliveries):
        self.name = name
        self.partner_id = partner_id
        self.deliveries = deliveries
    
    def total_earning(self):
        pass
    
    def display(self):
        x = self.total_earning()
        print(f'{self.name} , you have completed {self.deliveries} rides and your total earning is Rs {x}')
    
class BikeRider(DeliveryPartner):
    def __init__(self,name,partner_id,deliveries,km_travelled):
        super().__init__(name,partner_id,deliveries)
        self.km_travelled = km_travelled
    
    def total_earning(self):
        return 80 * self.deliveries + 5 * self.km_travelled

class Walker(DeliveryPartner):
    def __init__(self,name,partner_id,deliveries,rainy_deliveries):
        super().__init__(name,partner_id,deliveries)
        self.rainy_deliveries = rainy_deliveries
    
    def total_earning(self):
        return 60 * self.deliveries + 50 * self.rainy_deliveries

class CarDriver(DeliveryPartner):
    def __init__(self,name,partner_id,deliveries,fuel_cost):
        super().__init__(name,partner_id,deliveries)
        self.fuel_cost = fuel_cost
    
    def total_earning(self):
        return 120 * self.deliveries - self.fuel_cost



B1 = BikeRider("Santosh Rai", "B-01", 15, 42)
W1 = Walker("Kabita Maharjan", "W-01", 18, 5)
C1 = CarDriver("Roshan KC", "C-01", 20, 850)
B1.display()
W1.display()
C1.display()