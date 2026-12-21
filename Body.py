class body:
    def __init__( self, mass , heat_capacity , temperature ):
        if mass <= 0 :
            print(" mass must be bigger than 0 , use 1 [kg] instead ")
            mass = 1.0

        if heat_capacity <= 0:
            print("heat capacity must be bigger than 0, use 1 [J/kgC] instead")
            heat_capacity = 1.0

        if temperature < 0 :
            print("temperature must be 0 or more, use 0 C instead ")
            temperature = 0.0


        self.mass = mass
        self.heat_capacity = heat_capacity
        self.temperature = temperature

    def add_heat ( self , heat ):
        delta_t = heat / (self.mass * self.heat_capacity)
        self.temperature = self.temperature + delta_t
        return self.temperature


if __name__ == "__main__" :
    test_body = body(100,0.15,200)
    print("start temperature :" ,test_body.temperature)
    after_first = test_body.add_heat(20)
    print("after adding 20 J : " , after_first)
    after_second = test_body.add_heat(-40)
    print("after adding -40 J : " , after_second)
    if abs(after_first - 201.3333) < 0.001 and abs(after_second-198.6667) < 0.001 :
        print("add_heat work")
    else:
        print("add_heat wrong")
        