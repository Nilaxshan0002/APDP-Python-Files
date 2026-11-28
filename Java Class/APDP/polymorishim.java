package APDP;

/**
 *
 * @author Bcas Kandy Campus
 */
public class polymorishim {
    int add(int a, int b){
        return a + b;
    }
    double add(double a, double b){
        return a + b;
    }
    int add(int a, int b, int c){
        return a + b + c;
    }
    public static void main(String[] args) {
        polymorishim obj = new  polymorishim();
        
        System.out.println("Sum of 5 + 10: " + obj.add(5, 10));
        System.out.println("Sum of 2.5 + 3.5: " + obj.add(2.5, 3.5));
        System.out.println("Sum of 1 + 2 + 3: " + obj.add(1, 2, 3));
    }
}
