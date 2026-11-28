package APDP;

class Car{
    String brand;
    int year;
    
    public void displayInfo(){
        System.out.println("Car brand:" + brand);
        System.out.println("Year:" + year);
    }
}

public class main{
    public static void main(String[] args){
        Car myCar = new Car();
        
        myCar.brand = "Toyota";
        myCar.year = 2020;
        
        myCar.displayInfo();
    }
}