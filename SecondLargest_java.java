import java.util.Scanner;

public class SecondLargest {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("How many numbers? ");
        int n = sc.nextInt();

        if (n < 2) {
            System.out.println("Enter at least two numbers.");
            sc.close();
            return;
        }

        int largest = Integer.MIN_VALUE;
        int second = Integer.MIN_VALUE;

        System.out.println("Enter " + n + " integers:");
        for (int i = 0; i < n; i++) {
            int value = sc.nextInt();
            if (value > largest) {
                second = largest;
                largest = value;
            } else if (value > second && value < largest) {
                second = value;
            }
        }

        if (second == Integer.MIN_VALUE) {
            System.out.println("There is no distinct second-largest value.");
        } else {
            System.out.println("Second-largest distinct value: " + second);
        }
        sc.close();
    }
}
