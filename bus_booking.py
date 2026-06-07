class Bus:
    def __init__(self,route,total_seats):
        self.route = route
        self.total_seats = total_seats
        self.booked_seats = []
    
    def book_seat(self,seat_number,passenger_name):
        if seat_number in self.booked_seats:
            print(f'Seat number {seat_number} already booked. Please choose another seat.')
        else:
            self.booked_seats.append(seat_number)
            self.booked_seats.append(passenger_name)
            print(f'Seat {seat_number} successfully booked.')
    
    def available_seats(self):
        y = int(self.total_seats - len(self.booked_seats)/2)
        print(f'Available seats: {y}')
    
    def passenger_list(self):
        for i in range(0,len(self.booked_seats),2):
            print(f'Seat number {self.booked_seats[i]} is booked by {self.booked_seats[i+1]}')

bus = Bus('Kathmandu-Pokhara',10)

bus.book_seat(3,'Ramila Shrestha')
bus.book_seat(7,'Deepak Gurung')
bus.book_seat(3,'Anita Rai')
bus.book_seat(1,'Prakash Magar')
bus.book_seat(7,'Suman Tamang')

bus.available_seats()

bus.passenger_list()

    

