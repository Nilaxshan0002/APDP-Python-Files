package APDP;

/**
 *
 * @author Bcas Kandy Campus
 */
public class abstraction {
    public static void main(String[] args) {
        animal dog = new dog("Buddy");
        animal cat = new cat("Whiskers");
        
        dog.makeSound();//Woof! Woof!
        cat.makeSound();//Meow!
        
        dog.sleep();//Buddy is sleeping
        cat.sleep();//Whiskers is slepping
    }
}
abstract class animal{
    private String name;
    public animal(String name){
        this.name = name;
    }
    public void sleep(){
        System.out.println(name + "is sleeping");
    }
    public abstract void makeSound();
}
class dog extends animal{
    public dog(String name){
        super(name);
    }
    @Override
        public void makeSound(){
            System.out.println("Woof! Woof!");
        }
} 
class cat extends animal{
    public cat(String name){
        super(name);
    }
    @Override
    public void makeSound(){
        System.out.println("Meow!");
    }
}
