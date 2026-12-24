public class Demo {
    public static void main(String[] args) {
        Account acc = new Account();
        acc.deposit(100);
        acc.balance = -1000;
        System.out.println("withdraw 30: " + acc.withdraw(30) + ", balance " + acc.getBalance());
        System.out.println("withdraw 500: " + acc.withdraw(500) + ", balance " + acc.getBalance());
        try {
            acc.deposit(-5);
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
    }
}

class Account {
    double balance;

    double getBalance() { return balance; }

    void deposit(double amount) {
        if (amount <= 0) throw new IllegalArgumentException("deposit must be positive");
        balance += amount;
    }

    boolean withdraw(double amount) {
        if (amount <= 0 || amount > balance) return false;
        balance -= amount;
        return true;
    }
}

// requires Java 17
