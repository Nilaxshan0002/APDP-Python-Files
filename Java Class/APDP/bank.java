package APDP;

/**
 *
 * @author Bcas Kandy Campus
 */
public class bank {
    private int balance = 1000;
    
    public void deposit(int amount){
        if(amount > 0){
            balance = balance + amount;
            System.out.println("Deposited: Rs." + amount);
        }else{
            System.out.println("Invaild deposite amount.");
        }
    }
    public int getBalance(){
        return balance;
    }
    public static void main(String[] args){
        bank myAccount = new bank();
        System.out.println("Initial Balance: Rs." + myAccount.getBalance());
        myAccount.deposit(500);
        System.out.println("Updated Balance: Rs. " + myAccount.getBalance());
    }
}
