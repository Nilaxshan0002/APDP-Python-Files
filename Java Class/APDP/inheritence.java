package APDP;

/**
 *
 * @author Bcas Kandy Campus
 */
public class inheritence {
    public static void main(String[] args) {
        dog d = new dog();
        d.eat();
        d.bark();
    }
}
class animal{
    void eat(){
        System.out.println("This animal eats food.");
    }
}
class dog extends animal{
    void bark(){
        System.out.println("This dog barks.");
    }
}
