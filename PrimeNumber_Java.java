import java.util.Scanner;

public class PrimeNumber {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        boolean isPrime = n > 1;
        for (int i = 2; i <= n / i && isPrime; i++) {
            if (n % i == 0) isPrime = false;
        }

        System.out.println(n + (isPrime ? " is a prime number." : " is not a prime number."));
        sc.close();
    }
}
